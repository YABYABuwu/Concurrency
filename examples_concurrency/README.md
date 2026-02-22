# ตัวอย่าง Python Concurrency

โปรเจกต์นี้รวบรวมตัวอย่างการเขียนโปรแกรมแบบขนาน (concurrency) ใน Python หลายรูปแบบ ได้แก่ asyncio, threading, และ process pool พร้อมตัวอย่างที่เห็นผลลัพธ์จริง

## รายการไฟล์ตัวอย่าง


### 1. asyncio_sleep_example.py
ใช้ asyncio สร้าง task หลายงานที่รอเวลาพร้อมกัน ทำให้เห็นเหมือนทุก task ทำงานพร้อมกันและเสร็จที่เวลาที่กำหนดไว้

### 2. threading_example.py
ใช้ threading คำนวณผลรวมของตัวเลขในช่วงต่าง ๆ โดยแต่ละ thread จะคำนวณช่วงของตัวเลขที่กำหนด

### 3. processpool_example.py
ใช้ ProcessPoolExecutor คำนวณเลข Fibonacci หลายค่าพร้อมกัน โดยแต่ละ process จะคำนวณเลข Fibonacci ตามที่กำหนด

## วิธีใช้งาน

1. รันแต่ละไฟล์ตัวอย่าง
   ```bash
   python asyncio_sleep_example.py
   python threading_example.py
   python processpool_example.py
   ```

## หมายเหตุ
- ตัวอย่างนี้เหมาะสำหรับศึกษาการทำงานของ concurrency ใน Python
- สามารถปรับแต่งหรือทดลองเพิ่มเติมได้ตามต้องการ
