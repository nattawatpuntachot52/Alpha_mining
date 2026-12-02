# Plan Z1 (`B-218`) — MetaTrader 5 Expert Advisor

`Z1_B218_GridEA.mq5` เป็นพอร์ตตรง 1:1 ของกลยุทธ์ **Plan Z1 (`B-218`)** สำหรับ MetaTrader 5 (`.mq5`) โดยล็อกไทม์เฟรมสัญญาณแบบ **Fixed TF (`PERIOD_M15`)** แยกอิสระจากไทม์เฟรมหน้ากราฟ

## จุดเด่นของ EA ชุดนี้
- **Fixed TF (`InpSignalTF = PERIOD_M15`)**: คำนวณสัญญาณ `SpringHooke(45, -0.5, 0.6)` จากแท่งปิด (`shift >= 1`) บน `M15` ตลอดเวลา ไม่ว่าพี่จะเปิดดูกราฟบน `M1`, `M5`, `H1` หรือ `D1`
- **Dynamic Spacing (`InventoryHybridSpacing`)**: ใช้สูตร `inv_step_0.2_3.5_2.0_0.1_2.0` จาก Log-Return Volatility บน `InpVolTF = PERIOD_M1` ผสมสัดส่วนของที่ถือ (`rho^1.25`)
- **Pending Buy Limit + Native Broker TP**: วางคำสั่ง `ORDER_TYPE_BUY_LIMIT` พร้อมติด Take Profit (`+1.50% + 0.04% Buffer`) ไว้ที่ฝั่งโบรกเกอร์ตั้งแต่ตอนวางไม้ ถึงปิด MT5 หรือเน็ตหลุดโบรกเกอร์ก็ปิดกำไรให้เอง และมีตัวเช็กซ้ำ (`EnsureManagedPositionsHaveTP`) ให้ทุกไม้ที่ถืออยู่มี TP เสมอ
- **แยกอิสระ (`MANAGED_ONLY` via `InpMagicNumber = 218001`)**: นับเฉพาะ Position และ Pending Buy Limit ที่เป็น `MagicNumber` และ `_Symbol` ของ EA นี้เท่านั้น ไม่ยุ่งออเดอร์มือ/EA อื่น และไม่มีตัวกรอง Leverage/Margin ส่วนเกินมาขวางการยิงไม้

## วิธีติดตั้งและใช้งานบน MetaTrader 5
1. คัดลอกไฟล์ `mt5/Experts/Z1_B218_GridEA.mq5` ไปวางในโฟลเดอร์ `MQL5\Experts\` ของ MT5 (`File -> Open Data Folder -> MQL5 -> Experts`)
2. เปิด **MetaEditor** -> เปิดไฟล์ `Z1_B218_GridEA.mq5` -> กด **Compile (`F7`)**
3. ลาก `Z1_B218_GridEA` ไปวางบนกราฟคู่ที่ต้องการ (เช่น `ETHUSD` / `ETHUSDm`) แล้วเปิด **Algo Trading**
4. ตรวจสอบค่า `Inputs` ให้ตรงกับสัญลักษณ์และสเปกโบรกเกอร์ (เช่น `InpZoneLow = 1000`, `InpZoneHigh = 2000`, `InpOrderLot = 0.01`, `InpMaxOpenLots = 0.20`, `InpMagicNumber = 218001`)
