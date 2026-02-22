# Concurrency in Python (Thread, Asyncio, Process Pool)

## วัตถุประสงค์
โปรเจกต์นี้จัดทำขึ้นเพื่อทดลองและทำความเข้าใจการทำงานของ Concurrency ในภาษา Python โดยทดลองใช้ 3 วิธี ได้แก่

- Thread
- Asyncio
- Process Pool

เพื่อดูความแตกต่างของการทำงาน และลักษณะงานที่เหมาะสมกับแต่ละวิธี

---

## 1) Thread Example

ไฟล์: `thread_example.py`

โปรแกรมนี้จำลองการดาวน์โหลดไฟล์หลายไฟล์พร้อมกัน โดยใช้ `threading.Thread`

ลักษณะงาน:
- เหมาะกับงานประเภท I/O-bound เช่น การอ่านไฟล์ ดาวน์โหลดข้อมูล หรือเรียก API
- ทำงานพร้อมกันได้ แต่ยังใช้ CPU core เดียว (มีข้อจำกัดจาก GIL)

วิธีรัน:
```
python thread_example.py
```

---

## 2) Asyncio Example

ไฟล์: `asyncio_example.py`

โปรแกรมนี้จำลองการเรียก API หลายงานพร้อมกัน โดยใช้ `async/await`

ลักษณะงาน:
- เหมาะกับงานที่ต้องรอ เช่น รอข้อมูลจากเครือข่าย
- ทำงานแบบ asynchronous โดยไม่ต้องสร้างหลาย thread

วิธีรัน:
```
python asyncio_example.py
```

---

## 3) Process Pool Example

ไฟล์: `process_pool_example.py`

โปรแกรมนี้คำนวณผลรวมตัวเลขจำนวนมาก โดยใช้ `ProcessPoolExecutor`

ลักษณะงาน:
- เหมาะกับงานที่ใช้ CPU หนัก (CPU-bound)
- สามารถใช้หลาย CPU core ได้จริง
- ทำงานเร็วขึ้นเมื่อมีหลาย process

วิธีรัน:
```
python process_pool_example.py
```

---

## สรุปความแตกต่าง

| วิธี | เหมาะกับงานแบบ | ใช้หลาย CPU core |
|------|----------------|------------------|
| Thread | I/O-bound | ไม่ |
| Asyncio | I/O-bound | ไม่ |
| Process Pool | CPU-bound | ใช่ |

---

## บทสรุป

จากการทดลองพบว่า

- Thread และ Asyncio เหมาะกับงานที่ต้องรอ เช่น งานเครือข่าย
- Process Pool เหมาะกับงานที่ต้องคำนวณหนัก ๆ
- การเลือกใช้วิธีที่เหมาะสมช่วยให้โปรแกรมทำงานมีประสิทธิภาพมากขึ้น
