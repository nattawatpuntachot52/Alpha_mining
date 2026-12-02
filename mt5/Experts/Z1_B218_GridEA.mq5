//+------------------------------------------------------------------+
//|                                               Z1_B218_GridEA.mq5 |
//|                    Alpha_mining — Plan Z1 (B-218 Fixed-TF Grid)  |
//|         1:1 SpringHooke(45,-0.5,0.6) + InventoryHybridSpacing    |
//+------------------------------------------------------------------+
#property copyright "Alpha_mining"
#property version   "1.00"
#property description "Plan Z1 (B-218) Fixed-TF Grid EA: Buy Limit + Native Broker TP, MANAGED_ONLY MagicNumber Isolation"

#include <Trade\Trade.mqh>

//--- 1. Ownership & Fixed Timeframe
input group "=== 1. Ownership & Fixed Timeframe ==="
input ulong           InpMagicNumber       = 218001;      // Magic Number (MANAGED_ONLY isolation)
input string          InpOrderComment      = "Z1B218";    // Order Comment Tag
input ENUM_TIMEFRAMES InpSignalTF          = PERIOD_M15;  // Fixed Signal TF (independent of chart TF)
input ENUM_TIMEFRAMES InpVolTF             = PERIOD_M1;   // Fixed Volatility TF for InvStep Spacing

//--- 2. Zone, Lot Size & Exposure Cap (Zero Extra Margin/Leverage Gates)
input group "=== 2. Zone, Lot Size & Exposure Cap ==="
input double          InpZoneLow           = 1000.0;      // Zone Lower Bound
input double          InpZoneHigh          = 2000.0;      // Zone Upper Bound
input double          InpOrderLot          = 0.01;        // Lot Size per Buy Limit
input double          InpMaxOpenLots       = 0.20;        // Max Bot Committed Lots (Open + Pending)

//--- 3. B-218 Spring Hooke Signal (Fixed TF Closed Bars)
input group "=== 3. B-218 Spring Hooke Signal ==="
input int             InpHookePeriod       = 45;          // Hooke EMA/ATR Period
input double          InpHookeZBuy         = -0.5;        // Hooke Z-Buy Arm Threshold
input double          InpHookeZSell        = 0.6;         // Hooke Z-Sell Pause Threshold
input int             InpWarmupBars        = 300;         // Closed Bars for Causal Warmup

//--- 4. B-218 Inventory Hybrid Spacing (inv_step_0.2_3.5_2.0_0.1_2.0)
input group "=== 4. B-218 Inventory Hybrid Spacing ==="
input double          InpBaseSpacingPct    = 0.20;        // Base Spacing (%)
input double          InpVolMult           = 3.50;        // Log-Return Vol Multiplier
input double          InpInvGain           = 2.00;        // Inventory Expansion Gain
input int             InpVolWindow         = 60;          // Rolling Vol Window (bars on InpVolTF)
input double          InpMinSpacingPct     = 0.10;        // Minimum Spacing Floor (%)
input double          InpMaxSpacingPct     = 2.00;        // Maximum Spacing Cap (%)

//--- 5. Buy Limit & Broker Native Take Profit
input group "=== 5. Buy Limit & Native Broker TP ==="
input double          InpTpNetPct          = 1.50;        // Take Profit Net Target (%)
input double          InpTpBufferPct       = 0.04;        // Fee / Spread Buffer (%)
input int             InpLimitOffsetPoints = 10;          // Buy Limit Offset Below Bid/Ask (Points)
input ulong           InpDeviationPoints   = 20;          // Slippage Deviation (Points)
input bool            InpShowHUD           = true;        // Show On-Chart Status Comment

//--- Global State
CTrade   g_trade;
datetime g_lastSignalBarTime  = 0;
datetime g_lastVolBarTime     = 0;
datetime g_lastHistoryRefresh = 0;

int      g_signalState        = 1;     // +1 = ARMED, -1 = PAUSED
double   g_lastHookeDisp      = 0.0;
double   g_cachedVolCompPct   = 0.25;
double   g_currentSpacingPct  = 0.20;
double   g_realizedProfit     = 0.0;
int      g_closedDeals        = 0;
string   g_gateReason         = "INIT";

//+------------------------------------------------------------------+
//| Utility Math Helpers                                             |
//+------------------------------------------------------------------+
double ClampDouble(const double val, const double lo, const double hi)
{
   if(val < lo) return lo;
   if(val > hi) return hi;
   return val;
}

double GetTickSize()
{
   double ts = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE);
   if(ts <= 0.0) ts = SymbolInfoDouble(_Symbol, SYMBOL_POINT);
   return (ts > 0.0 ? ts : 0.01);
}

double RoundPriceDown(const double price)
{
   double ts = GetTickSize();
   int digits = (int)SymbolInfoInteger(_Symbol, SYMBOL_DIGITS);
   return NormalizeDouble(MathFloor((price + 1e-12) / ts) * ts, digits);
}

double RoundPriceUp(const double price)
{
   double ts = GetTickSize();
   int digits = (int)SymbolInfoInteger(_Symbol, SYMBOL_DIGITS);
   return NormalizeDouble(MathCeil((price - 1e-12) / ts) * ts, digits);
}

double NormalizeVolume(const double rawLot)
{
   double vmin  = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN);
   double vmax  = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX);
   double vstep = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   if(vstep <= 0.0) vstep = 0.01;
   double lot = MathMax(rawLot, vmin);
   lot = MathFloor((lot + 1e-12) / vstep) * vstep;
   lot = ClampDouble(lot, vmin, vmax);
   int volDigits = 2;
   if(vstep < 0.001)      volDigits = 4;
   else if(vstep < 0.01)  volDigits = 3;
   else if(vstep < 0.1)   volDigits = 2;
   else if(vstep < 1.0)   volDigits = 1;
   else                   volDigits = 0;
   return NormalizeDouble(lot, volDigits);
}

//+------------------------------------------------------------------+
//| Exact LGB154 within_spacing proximity guard                      |
//+------------------------------------------------------------------+
bool WithinSpacing(const double a, const double b, const double spacingPct, const double tick)
{
   double lower = MathMin(a, b);
   if(lower <= 0.0) return true;
   double threshold = (lower * spacingPct / 100.0) - (tick * 0.01);
   return (MathAbs(a - b) < threshold);
}

//+------------------------------------------------------------------+
//| Exact SpringHookeSignal(period, z_buy, z_sell) on Fixed SignalTF |
//+------------------------------------------------------------------+
bool RefreshHookeSignal(const bool force)
{
   datetime barTime = iTime(_Symbol, InpSignalTF, 1);
   if(barTime <= 0)
      return false;
   if(!force && barTime == g_lastSignalBarTime)
      return true;

   int barsNeeded = MathMax(InpWarmupBars, InpHookePeriod * 4);
   MqlRates rates[];
   ArraySetAsSeries(rates, false); // chronological: rates[0] oldest -> rates[copied-1] latest closed bar
   int copied = CopyRates(_Symbol, InpSignalTF, 1, barsNeeded, rates);
   if(copied < MathMax(5, InpHookePeriod))
      return false;

   double alpha     = 2.0 / ((double)InpHookePeriod + 1.0);
   double ema       = 0.0;
   double atr       = 0.0;
   double prevClose = 0.0;
   int    state     = 1;
   double disp      = 0.0;

   for(int i = 0; i < copied; i++)
   {
      double c = rates[i].close;
      double h = rates[i].high;
      double l = rates[i].low;
      double tr = (i == 0)
                  ? (h - l)
                  : MathMax(h - l, MathMax(MathAbs(h - prevClose), MathAbs(l - prevClose)));
      prevClose = c;
      ema = (i == 0) ? c  : (alpha * c  + (1.0 - alpha) * ema);
      atr = (i == 0) ? tr : (alpha * tr + (1.0 - alpha) * atr);
      if(atr > 1e-12)
      {
         disp = (c - ema) / atr;
         if(disp <= InpHookeZBuy)
            state = 1;
         else if(disp >= InpHookeZSell)
            state = -1;
      }
   }

   g_signalState       = state;
   g_lastHookeDisp     = disp;
   g_lastSignalBarTime = barTime;
   return true;
}

//+------------------------------------------------------------------+
//| Exact LogReturnVolSpacing component on Fixed VolTF               |
//+------------------------------------------------------------------+
void RefreshVolComponent(const bool force)
{
   datetime barTime = iTime(_Symbol, InpVolTF, 1);
   if(barTime <= 0)
      return;
   if(!force && barTime == g_lastVolBarTime)
      return;

   int need = InpVolWindow + 1;
   double closes[];
   ArraySetAsSeries(closes, false); // chronological oldest -> newest closed bar
   int copied = CopyClose(_Symbol, InpVolTF, 1, need, closes);
   if(copied < MathMin(11, need))
      return;

   int n = copied - 1;
   double sum = 0.0;
   double sum2 = 0.0;
   for(int i = 1; i < copied; i++)
   {
      double prev = MathMax(closes[i - 1], 1e-9);
      double curr = MathMax(closes[i], 1e-9);
      double r    = MathLog(curr / prev);
      sum  += r;
      sum2 += r * r;
   }

   if(n >= MathMin(10, InpVolWindow))
   {
      double variance = MathMax(0.0, (sum2 - (sum * sum) / (double)n) / (double)MathMax(1, n - 1));
      double sigmaPct = 100.0 * MathSqrt(variance);
      g_cachedVolCompPct = ClampDouble(InpVolMult * sigmaPct, 0.02, 25.0);
   }
   g_lastVolBarTime = barTime;
}

double ComputeInventoryHybridSpacingPct(const double committedLots)
{
   double rho = (InpMaxOpenLots > 0.0) ? ClampDouble(committedLots / InpMaxOpenLots, 0.0, 1.0) : 1.0;
   double volComp = (InpVolMult > 0.0) ? g_cachedVolCompPct : 0.0;
   double core = MathMax(InpBaseSpacingPct, volComp);
   double scaled = core * (1.0 + InpInvGain * MathPow(rho, 1.25));
   return ClampDouble(scaled, InpMinSpacingPct, InpMaxSpacingPct);
}

//+------------------------------------------------------------------+
//| MANAGED_ONLY Position & Pending Order Inspection                 |
//+------------------------------------------------------------------+
void CollectManagedState(double &openLots, double &pendingLots, double &floatingPnL,
                         double &openEntries[], ulong &pendingTickets[], double &pendingPrices[])
{
   openLots    = 0.0;
   pendingLots = 0.0;
   floatingPnL = 0.0;
   ArrayResize(openEntries, 0);
   ArrayResize(pendingTickets, 0);
   ArrayResize(pendingPrices, 0);

   int totalPos = PositionsTotal();
   for(int i = 0; i < totalPos; i++)
   {
      ulong ticket = PositionGetTicket(i);
      if(ticket == 0) continue;
      if(PositionGetString(POSITION_SYMBOL) != _Symbol) continue;
      if((ulong)PositionGetInteger(POSITION_MAGIC) != InpMagicNumber) continue;
      if((ENUM_POSITION_TYPE)PositionGetInteger(POSITION_TYPE) != POSITION_TYPE_BUY) continue;

      double vol   = PositionGetDouble(POSITION_VOLUME);
      double entry = PositionGetDouble(POSITION_PRICE_OPEN);
      openLots    += vol;
      floatingPnL += PositionGetDouble(POSITION_PROFIT) + PositionGetDouble(POSITION_SWAP);

      int n = ArraySize(openEntries);
      ArrayResize(openEntries, n + 1);
      openEntries[n] = entry;
   }

   int totalOrd = OrdersTotal();
   for(int j = 0; j < totalOrd; j++)
   {
      ulong ticket = OrderGetTicket(j);
      if(ticket == 0) continue;
      if(OrderGetString(ORDER_SYMBOL) != _Symbol) continue;
      if((ulong)OrderGetInteger(ORDER_MAGIC) != InpMagicNumber) continue;
      if((ENUM_ORDER_TYPE)OrderGetInteger(ORDER_TYPE) != ORDER_TYPE_BUY_LIMIT) continue;

      double vol   = OrderGetDouble(ORDER_VOLUME_CURRENT);
      double price = OrderGetDouble(ORDER_PRICE_OPEN);
      pendingLots += vol;

      int m = ArraySize(pendingTickets);
      ArrayResize(pendingTickets, m + 1);
      ArrayResize(pendingPrices, m + 1);
      pendingTickets[m] = ticket;
      pendingPrices[m]  = price;
   }
}

//+------------------------------------------------------------------+
//| Ensure Every Managed Open BUY Position Has Native Broker TP      |
//+------------------------------------------------------------------+
void EnsureManagedPositionsHaveTP()
{
   double bid       = SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double point     = SymbolInfoDouble(_Symbol, SYMBOL_POINT);
   double tick      = GetTickSize();
   double stopDist  = (double)SymbolInfoInteger(_Symbol, SYMBOL_TRADE_STOPS_LEVEL) * point;
   double freezeDst = (double)SymbolInfoInteger(_Symbol, SYMBOL_TRADE_FREEZE_LEVEL) * point;
   double markup    = 1.0 + (InpTpNetPct + InpTpBufferPct) / 100.0;

   int totalPos = PositionsTotal();
   for(int i = 0; i < totalPos; i++)
   {
      ulong ticket = PositionGetTicket(i);
      if(ticket == 0) continue;
      if(PositionGetString(POSITION_SYMBOL) != _Symbol) continue;
      if((ulong)PositionGetInteger(POSITION_MAGIC) != InpMagicNumber) continue;
      if((ENUM_POSITION_TYPE)PositionGetInteger(POSITION_TYPE) != POSITION_TYPE_BUY) continue;

      double curTP = PositionGetDouble(POSITION_TP);
      if(curTP > 0.0) continue;

      double entry = PositionGetDouble(POSITION_PRICE_OPEN);
      double sl    = PositionGetDouble(POSITION_SL);
      double minValidTP = RoundPriceUp(bid + MathMax(stopDist, tick));
      double targetTP   = MathMax(RoundPriceUp(entry * markup), minValidTP);

      if(freezeDst > 0.0 && MathAbs(targetTP - bid) <= freezeDst)
         continue;

      g_trade.PositionModify(ticket, sl, targetTP);
   }
}

//+------------------------------------------------------------------+
//| Refresh Realized Profit Strictly for This MagicNumber            |
//+------------------------------------------------------------------+
void RefreshManagedHistory(const bool force)
{
   datetime now = TimeCurrent();
   if(!force && (now - g_lastHistoryRefresh) < 10)
      return;
   if(!HistorySelect(0, now + 60))
      return;

   double totalNet = 0.0;
   int    closed   = 0;
   int    deals    = HistoryDealsTotal();
   for(int i = 0; i < deals; i++)
   {
      ulong dealTicket = HistoryDealGetTicket(i);
      if(dealTicket == 0) continue;
      if(HistoryDealGetString(dealTicket, DEAL_SYMBOL) != _Symbol) continue;
      if((ulong)HistoryDealGetInteger(dealTicket, DEAL_MAGIC) != InpMagicNumber) continue;

      ENUM_DEAL_ENTRY entryType = (ENUM_DEAL_ENTRY)HistoryDealGetInteger(dealTicket, DEAL_ENTRY);
      double profit = HistoryDealGetDouble(dealTicket, DEAL_PROFIT)
                    + HistoryDealGetDouble(dealTicket, DEAL_COMMISSION)
                    + HistoryDealGetDouble(dealTicket, DEAL_SWAP);
      totalNet += profit;
      if(entryType == DEAL_ENTRY_OUT || entryType == DEAL_ENTRY_INOUT || entryType == DEAL_ENTRY_OUT_BY)
         closed++;
   }

   g_realizedProfit     = totalNet;
   g_closedDeals        = closed;
   g_lastHistoryRefresh = now;
}

//+------------------------------------------------------------------+
//| On-Chart HUD                                                     |
//+------------------------------------------------------------------+
void RenderHUD(const double openLots, const double pendingLots, const double floatingPnL)
{
   if(!InpShowHUD) return;
   string sigStr = (g_signalState == 1) ? "ARMED (+1)" : "PAUSED (-1)";
   string text = StringFormat(
      "=== Plan Z1 · B-218 MT5 EA (MANAGED_ONLY) ===\n"
      "Symbol: %s | Magic: %I64u | Fixed Signal TF: %s (Vol TF: %s)\n"
      "Zone: %.2f .. %.2f | Lot: %.3f | Cap: %.3f / %.2f (Pending: %.3f)\n"
      "Hooke(45,-0.5,0.6): %s (disp=%.3f) | InvStep Spacing: %.2f%%\n"
      "TP Target: +%.2f%% (+%.2f%% buf) | Gate: %s\n"
      "Bot Realized: %.2f (%d exits) | Bot Floating: %.2f",
      _Symbol,
      InpMagicNumber,
      EnumToString(InpSignalTF),
      EnumToString(InpVolTF),
      InpZoneLow, InpZoneHigh,
      NormalizeVolume(InpOrderLot),
      openLots, InpMaxOpenLots, pendingLots,
      sigStr, g_lastHookeDisp, g_currentSpacingPct,
      InpTpNetPct, InpTpBufferPct, g_gateReason,
      g_realizedProfit, g_closedDeals, floatingPnL
   );
   Comment(text);
}

//+------------------------------------------------------------------+
//| Expert Initialization                                            |
//+------------------------------------------------------------------+
int OnInit()
{
   if(InpZoneLow <= 0.0 || InpZoneHigh <= InpZoneLow)
   {
      Print("Z1_B218_GridEA: Invalid zone bounds.");
      return INIT_PARAMETERS_INCORRECT;
   }
   if(InpHookePeriod < 5 || InpVolWindow < 5 || InpMaxOpenLots <= 0.0 || InpOrderLot <= 0.0)
   {
      Print("Z1_B218_GridEA: Invalid strategy parameters.");
      return INIT_PARAMETERS_INCORRECT;
   }

   g_trade.SetExpertMagicNumber(InpMagicNumber);
   g_trade.SetDeviationInPoints(InpDeviationPoints);
   g_trade.SetTypeFillingBySymbol(_Symbol);

   RefreshHookeSignal(true);
   RefreshVolComponent(true);
   RefreshManagedHistory(true);
   EventSetTimer(1);
   return INIT_SUCCEEDED;
}

void OnDeinit(const int reason)
{
   EventKillTimer();
   if(InpShowHUD)
      Comment("");
}

void OnTradeTransaction(const MqlTradeTransaction &trans, const MqlTradeRequest &request, const MqlTradeResult &result)
{
   if(trans.type == TRADE_TRANSACTION_DEAL_ADD)
      RefreshManagedHistory(true);
}

void OnTimer()
{
   OnTick();
}

//+------------------------------------------------------------------+
//| Core Execution Loop (Buy Limit + Native Broker TP)               |
//+------------------------------------------------------------------+
void OnTick()
{
   if(!RefreshHookeSignal(false))
   {
      g_gateReason = "WARMUP_SIGNAL_TF";
      return;
   }
   RefreshVolComponent(false);
   RefreshManagedHistory(false);

   // 1. Always guarantee broker-side TP on every owned open BUY position
   EnsureManagedPositionsHaveTP();

   // 2. Collect MANAGED_ONLY positions & pending Buy Limits
   double openLots = 0.0, pendingLots = 0.0, floatingPnL = 0.0;
   double openEntries[];
   ulong  pendingTickets[];
   double pendingPrices[];
   CollectManagedState(openLots, pendingLots, floatingPnL, openEntries, pendingTickets, pendingPrices);

   double committedLots = openLots + pendingLots;
   g_currentSpacingPct  = ComputeInventoryHybridSpacingPct(openLots);

   double bid      = SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double ask      = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   double point    = SymbolInfoDouble(_Symbol, SYMBOL_POINT);
   double tick     = GetTickSize();
   double stopDist = (double)SymbolInfoInteger(_Symbol, SYMBOL_TRADE_STOPS_LEVEL) * point;
   double offset   = MathMax(stopDist + tick, (double)InpLimitOffsetPoints * point);

   // Sort open entries descending and step Buy Limit down below held spacing so Bid rests on-book before dips
   int nEntries = ArraySize(openEntries);
   if(nEntries > 1)
   {
      for(int a = 0; a < nEntries - 1; a++)
      {
         for(int b = a + 1; b < nEntries; b++)
         {
            if(openEntries[b] > openEntries[a])
            {
               double tmp = openEntries[a];
               openEntries[a] = openEntries[b];
               openEntries[b] = tmp;
            }
         }
      }
   }

   // Pending Buy Limit must sit strictly below Ask (and Bid - offset) to satisfy broker stops level
   double rawBuyLimit = MathMin(bid, ask - offset);
   double targetBuy   = RoundPriceDown(rawBuyLimit);
   double spRatio     = 1.0 + g_currentSpacingPct / 100.0;
   for(int k = 0; k < nEntries; k++)
   {
      double ep = openEntries[k];
      if(ep > 0.0 && WithinSpacing(targetBuy, ep, g_currentSpacingPct, tick))
      {
         double stepDown = RoundPriceDown(ep / spRatio);
         while(stepDown > 0.0 && WithinSpacing(stepDown, ep, g_currentSpacingPct, tick))
            stepDown = RoundPriceDown(stepDown - tick);
         if(stepDown < targetBuy)
            targetBuy = stepDown;
      }
   }

   // 3. Manage existing pending Buy Limits (cancel if signal paused, out-of-zone, spacing conflict, or repriced up)
   int activePending = ArraySize(pendingTickets);
   for(int i = 0; i < activePending; i++)
   {
      double ordPrice = pendingPrices[i];
      bool outOfZone  = (ordPrice < InpZoneLow || ordPrice > InpZoneHigh);
      bool sigPaused  = (g_signalState != 1);
      bool spConflict = false;
      for(int c = 0; c < nEntries; c++)
      {
         if(openEntries[c] > 0.0 && WithinSpacing(ordPrice, openEntries[c], g_currentSpacingPct, tick))
         {
            spConflict = true;
            break;
         }
      }
      bool movedUp    = (targetBuy > ordPrice) && !WithinSpacing(targetBuy, ordPrice, g_currentSpacingPct, tick);
      bool extraOrder = (i > 0); // enforce single active Buy Limit

      if(outOfZone || sigPaused || spConflict || movedUp || extraOrder)
      {
         g_trade.OrderDelete(pendingTickets[i]);
      }
   }

   // Re-read pending count if any order was deleted
   if(activePending > 0)
   {
      CollectManagedState(openLots, pendingLots, floatingPnL, openEntries, pendingTickets, pendingPrices);
      committedLots = openLots + pendingLots;
      g_currentSpacingPct = ComputeInventoryHybridSpacingPct(openLots);
   }

   if(ArraySize(pendingTickets) > 0)
   {
      g_gateReason = StringFormat("RESTING_BUY_LIMIT @ %.2f", pendingPrices[0]);
      RenderHUD(openLots, pendingLots, floatingPnL);
      return;
   }

   // 4. Evaluate B-218 entry conditions (NO extra margin/leverage/foreign position gates)
   if(g_signalState != 1)
   {
      g_gateReason = "HOOKE_PAUSED (-1)";
      RenderHUD(openLots, pendingLots, floatingPnL);
      return;
   }
   if(targetBuy < InpZoneLow || targetBuy > InpZoneHigh)
   {
      g_gateReason = StringFormat("OUT_OF_ZONE (%.2f)", targetBuy);
      RenderHUD(openLots, pendingLots, floatingPnL);
      return;
   }

   double orderLot = NormalizeVolume(InpOrderLot);
   if(committedLots + orderLot > InpMaxOpenLots + 1e-9)
   {
      g_gateReason = StringFormat("CAP_REACHED (%.3f/%.2f)", committedLots, InpMaxOpenLots);
      RenderHUD(openLots, pendingLots, floatingPnL);
      return;
   }

   // Spacing check against all owned open BUY positions
   nEntries = ArraySize(openEntries);
   for(int k = 0; k < nEntries; k++)
   {
      if(WithinSpacing(targetBuy, openEntries[k], g_currentSpacingPct, tick))
      {
         g_gateReason = StringFormat("SPACING_LOCK (%.2f%% near %.2f)", g_currentSpacingPct, openEntries[k]);
         RenderHUD(openLots, pendingLots, floatingPnL);
         return;
      }
   }

   // 5. Place Pending Buy Limit with Native Broker Take Profit (+1.50% + Buffer)
   double markup   = 1.0 + (InpTpNetPct + InpTpBufferPct) / 100.0;
   double tpPrice  = RoundPriceUp(targetBuy * markup);
   if(tpPrice <= targetBuy + stopDist)
      tpPrice = RoundPriceUp(targetBuy + stopDist + tick);

   if(g_trade.BuyLimit(orderLot, targetBuy, _Symbol, 0.0, tpPrice, ORDER_TIME_GTC, 0, InpOrderComment))
   {
      g_gateReason = StringFormat("BUY_LIMIT_PLACED @ %.2f (TP %.2f)", targetBuy, tpPrice);
   }
   else
   {
      g_gateReason = StringFormat("ORDER_ERR (%u)", g_trade.ResultRetcode());
   }

   RenderHUD(openLots, pendingLots, floatingPnL);
}
//+------------------------------------------------------------------+
