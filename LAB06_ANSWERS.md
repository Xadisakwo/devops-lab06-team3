
# Lab 06 คำตอบกลุ่ม (team 3 ) 
## Q0 บันทึกตารางบทบาทของกลุ่ม (ชื่อ, username GitHub, บทบาท, ฟีเจอร์, การ์ด, ผู้รีวิว)
Answer :  
| ชื่อ-นามสกุล (รหัส) | username GitHub | บทบาทเพิ่มเติม | ฟีเจอร์ส่วนที่ 3 | การ์ดส่วนที่ 4 | เป็นผู้รีวิว PR ของ | | :--- | :--- | :--- | :--- | :--- | :--- | | 1. นายอดิศักดิ์ ว่องย่อง (IT431 050) | ‘Xadisakwo’ | **Maintainer:** สร้าง repo, ตั้ง Ruleset, merge PR | `factorial(n)` | ตัดสินการ merge | สมาชิก 2 (นายธนเกียรติ) | | 2. นายธนเกียรติ เปรมมุณี (IT431 022) | ‘thanakiadp-boop’ | **Scribe:** รวบรวมคำตอบกลุ่มลง `LAB06_ANSWERS.md` | `average(numbers)` | Breaker (4.1) | สมาชิก 3 (นางสาวสุวณี) | | 3. นางสาวสุวณี ศรีเหมือนทอง (IT431 053) | ‘suwanees-sys’| **CI keeper:** เพิ่ม `ci.yml` ในส่วนที่ 2 ดูแลว่าทุก PR ผูก Issue และ CI ✓ ก่อนขอรีวิว | `percent(part, whole)` | X (4.2) | สมาชิก 4 (นายชนาธิป) | | 4. นายชนาธิป นวลประจักษ์ (IT431 045) | ‘cocowanmak-007’| **Log reader:** สรุปผลทุก run ในแท็บ Actions ลงตารางส่วนที่ 3–4 | `maximum(numbers)` | Y (4.2) | สมาชิก 1 (นายอดิศักดิ์) |
## Q1 วางผล echo $? ทั้ง 2 ครั้ง และอธิบายว่า CI ตัดสิน ✓ / ✗ จากอะไร ทำไมกรณีไม่เจอเทสต์เลย (exit code 5) จึงต้องนับเป็น ✗
Answer : 
ครั้งที่ 1 :
 $ echo $? 
0
ครั้งที่ 2 :
$echo$? 
5
CI ตัดสิน ✓ / X จากอะไร: CI ไม่ได้อ่านข้อความคำว่า PASSED หรือ FAILED บนหน้าจอ แต่จะตัดสินจาก exit code ของคำสั่งที่รัน โดยถือว่า 0 คือสำเร็จ (✓) และค่าอื่นที่ไม่ใช่ 0 คือล้มเหลว (X)
ทำไมกรณีไม่เจอเทสต์เลย (exit code 5) จึงต้องนับเป็น X: เพราะการที่ไม่มีเทสต์ถูกรันเลย (เช่น ตั้งชื่อไฟล์หรือฟังก์ชันเทสต์ผิด หรือพิมพ์คำสั่งกรองผิด) ไม่ได้แปลว่าโค้ดผ่านการทดสอบแล้ว หาก CI นับเป็น ✓ จะทำให้เกิดความเข้าใจผิดว่าโค้ดปลอดภัยทั้งที่จริง ๆ ยังไม่ได้ถูกทดสอบเลย จึงต้องคืนค่า exit code 5 เพื่อให้ CI แจ้งเตือนเป็น X

## Q2.1 ทำตารางจับคู่คำศัพท์กับบรรทัดใน ci.yml ของกลุ่ม: workflow, event (2 ตัว), job, runner, step ที่ใช้ uses, step ที่ใช้ run และตอบว่าถ้าลบ step Checkout code ออกจะเกิดอะไร เพราะอะไร
Answer : 
| คำศัพท์ | บรรทัด / โค้ดใน `ci.yml` | | :--- | :--- | | **workflow** | `name: Python CI` | | **event (ตัวที่ 1)** | `push:` (พร้อม `branches: [ main ]`) | | **event (ตัวที่ 2)** | `pull_request:` (พร้อม `branches: [ main ]`) | | **job** | `test:` (อยู่ภายใต้ `jobs:`) | | **runner** | `runs-on: ubuntu-latest` | | **step ที่ใช้ `uses`** | `- name: Checkout code` → `uses: actions/checkout@v5`<br>`- name: Setup Python` → `uses: actions/setup-python@v6` | | **step ที่ใช้ `run`** | `- name: Install dependencies` → `run: pip install -r requirements.txt`<br>`- name: Run tests` → `run: pytest -v` | ### ถ้าลบ step `Checkout code` ออกจะเกิดอะไร และเพราะอะไร * **จะเกิดอะไรขึ้น:** Workflow จะ **ล้มเหลว (X)** ตั้งแต่ step ที่เรียกใช้ไฟล์ในโปรเจกต์ (`pip install -r requirements.txt` หาไฟล์ไม่เจอ และ `pytest -v` หาไฟล์โค้ดหรือเทสต์ไม่เจอ) * **เพราะอะไร:** Runner (`ubuntu-latest`) เป็นเครื่องเสมือนเปล่า ๆ ที่เพิ่งสร้างขึ้นมาใหม่ ไม่มีโค้ดของ repository อยู่ในเครื่องนั้นโดยอัตโนมัติ การใช้ `actions/checkout@v5` คือการดึงโค้ดลงมาไว้ใน runner เพื่อให้ step อื่นทำงานต่อได้
 ## Q2.2 PR ที่เพิ่ม ci.yml ทำให้เกิด run กี่ครั้ง จาก event ใดบ้าง (ดูแท็บ Actions) และทำไมต้องรอให้ workflow รันก่อนจึงเลือก check ได้ และทำไมชื่อ check คือ test ไม่ใช่ ci.yml หรือ Python CI
Answer : 
* **PR ที่เพิ่ม `ci.yml` ทำให้เกิด run กี่ครั้ง และจาก event ใดบ้าง:** เกิดทั้งหมด **2 ครั้ง** คือจาก event **`pull_request`** (ตอนเปิด PR `#2`) และจาก event **`push`** (ตอน merge PR `#2` เข้า `main`) * **ทำไมต้องรอให้ workflow รันก่อนจึงเลือก check ได้:** เพราะ GitHub จะแสดงรายชื่อ status check ให้เลือกใน Ruleset ก็ต่อเมื่อ check นั้นเคยรันและส่งผลกลับมายัง GitHub แล้วอย่างน้อย 1 ครั้ง * **ทำไมชื่อ check คือ `test` ไม่ใช่ `ci.yml` หรือ `Python CI`:** เพราะ `ci.yml` คือชื่อไฟล์ และ `Python CI` คือชื่อ workflow แต่สิ่งที่ Ruleset ใช้บังคับให้ผ่านคือชื่อของ **job** ซึ่งตั้ง key ไว้ว่า `test:` ภายใต้ `jobs:`
## Q3 บันทึกตารางด้านบนลง LAB06_ANSWERS.md (Log reader นับจำนวน run จากแท็บ Actions) ถ้ามี run ✗ ให้ระบุสาเหตุจาก log
Answer : 
| สมาชิก | Issue # | ชื่อ branch | PR # | run ของ PR (✓ / X) | เกิด conflict? | ผู้รีวิว | | :--- | :--- | :--- | :--- | :--- | :--- | :--- | | 1. นายอดิศักดิ์ ว่องย่อง (`Xadisakwo`) | `#4` | `feature/factorial` | `#3` | ✓ 1/1 | ☐ ใช่ ☐ ไม่ | สมาชิก 4 (`cocowanmak-007`) | | 2. นายธนเกียรติ เปรมมุณี (`thanakiadp-boop`) | `#5` | `feature/average` | `#6` | ✓ 1/1 | ☐ ใช่ ☐ ไม่ | สมาชิก 1 (`Xadisakwo`) | | 3. นางสาวสุวณี ศรีเหมือนทอง (`suwanees-sys`) | `#8` | `feature/percent` | `#10` | ✓ 1/1 | ☐ ใช่ ☐ ไม่ | สมาชิก 2 (`thanakiadp-boop`) | | 4. นายชนาธิป นวลประจักษ์ (`cocowanmak-007`) | `#7` | `feature/maximum` | `#9` | ✓ 1/1 | ☐ ใช่ ☐ ไม่ | สมาชิก 3 (`suwanees-sys`) |
## Q4.1 บันทึกตารางด้านบน และอธิบายว่าใน 4.1 ทำไม Approve แล้วยัง merge ไม่ได้ ถ้าไม่ได้ติ๊ก Require status checks to pass จะเกิดอะไรขึ้น
Answer : 
| สถานการณ์ | ผู้ถือการ์ด | PR # ที่เกี่ยวข้อง | run X อยู่ที่ (PR หรือ main) และบรรทัดสาเหตุใน log | แก้ด้วย PR # / ใช้เวลากี่นาที | | :--- | :--- | :--- | :--- | :--- | | **4.1 Breaker** | นายธนเกียรติ (`thanakiadp-boop`) | `#11 PR docs/add-docstring>` | **อยู่ที่ PR:** `FAILED test_calculator.py::test_add - assert 6 == 5` (exit code 1) | แก้ใน PR เดิม (push เพิ่ม) / `17` นาที | | **4.2 X / Y** | X: นางสาวสุวณี (`suwanees-sys`)<br>Y: นายชนาธิป (`cocowanmak-007`) | X: `#13`<br>Y: `#14` | **อยู่ที่ main:** `FAILED test_square.py::test_square - NameError: name 'multiply' is not defined` (exit code 1) | `#<เลข PR fix/square-uses-times>` / `<เวลา>` นาที | * **ทำไมใน 4.1 Approve แล้วยัง merge ไม่ได้:** เพราะ Ruleset `protect-main` บังคับไว้ทั้ง **2 เงื่อนไข** คือต้องมี **1 approving review** และ **status check `test` ต้องผ่าน (✓)** แม้ผู้รีวิวจะกด Approve ไปแล้ว แต่เมื่อ CI รันแล้วขึ้น **X** ปุ่ม Merge จึงถูกบล็อกไว้ * **ถ้าไม่ได้ติ๊ก `Require status checks to pass` จะเกิดอะไรขึ้น:** ผู้ดูแล (Maintainer) จะสามารถกด Merge โค้ดที่มีบั๊ก (`return a + b + 1`) เข้าสู่ `main` ได้ทันที ทำให้โค้ดบน `main` พังและเทสต์ไม่ผ่าน
## Q4.2 ทำไม PR ของ X และ Y ผ่าน CI ทั้งคู่และไม่มี conflict แต่ main กลับพัง เชื่อมกับเหตุการณ์ในสไลด์ 3 และบอกว่าแต่ละ PR ถูกทดสอบกับโค้ดชุดไหน
Answer : 
* **สาเหตุ:** ทั้งสองคนแตก branch ออกมาจาก `main` ชุดเดียวกันและแก้คนละส่วนที่ไม่ชนกัน (X แก้ชื่อฟังก์ชัน `multiply` เป็น `times` ใน `calculator.py` และ `test_calculator.py` ส่วน Y เพิ่มฟังก์ชัน `square` ท้าย `calculator.py` และสร้างไฟล์ใหม่ `test_square.py`) จึงไม่เกิด merge conflict และ CI ของแต่ละ PR ผ่านทั้งคู่ * **แต่ละ PR ถูกทดสอบกับโค้ดชุดไหน:** * PR ของ **X** ถูกทดสอบกับโค้ด `main` เดิม + การเปลี่ยนชื่อ `multiply` → `times` (ยังไม่มี `square`) จึงผ่าน * PR ของ **Y** ถูกทดสอบกับโค้ด `main` เดิม + ฟังก์ชัน `square` (ยังมี `multiply` อยู่) จึงผ่าน * **เชื่อมกับเหตุการณ์ในสไลด์ 3:** ตรงกับเหตุการณ์ **"พุธ: B เปลี่ยนชื่อฟังก์ชันที่ A เรียกใช้"** พอ merge X เข้า `main` แล้ว merge Y ตามทันทีโดยไม่ทดสอบใหม่ โค้ดที่รวมกันบน `main` จึงเกิด `NameError: name 'multiply' is not defined`
## Q4.3 Require branches to be up to date before merging ป้องกันสถานการณ์ 4.2 ได้อย่างไร และมีข้อเสียอะไรเมื่อทีมใหญ่ขึ้น
Answer : 
* **ป้องกันสถานการณ์ 4.2 ได้อย่างไร:** เมื่อเปิดใช้งานตัวเลือกนี้ หลังจาก PR ของ X ถูก merge เข้า `main` ไปแล้ว PR ของ Y จะถูกบล็อกไม่ให้ merge และจะแสดงปุ่ม **Update branch** เพื่อบังคับให้ดึงโค้ดล่าสุดจาก `main` มารวมเข้า branch ของ Y แล้วให้ CI รันทดสอบใหม่ทั้งหมดก่อน ทำให้พบ error (`NameError`) บน PR ของ Y และแก้ได้ทันก่อนเข้าสู่ `main` * **มีข้อเสียอะไรเมื่อทีมใหญ่ขึ้น:** เมื่อมีสมาชิกเปิด PR พร้อมกันจำนวนมาก ทุกครั้งที่ PR หนึ่งถูก merge PR ที่เหลือทั้งหมดจะล้าสมัย (out of date) ทันที ทำให้ต้องกด **Update branch** และรอคิว CI รันใหม่ซ้ำ ๆ ส่งผลให้เกิดคอขวดและใช้เวลานานขึ้นกว่าจะ merge ได้แต่ละ PR
## Q5 วางผล git log --oneline --graph --all และ git shortlog -sn HEAD หลัง merge PR ทั้งหมดแล้ว และแนบภาพหน้าจอแท็บ Actions และ Insights → Network ใน LMS
Answer : * cfe5cca (HEAD -> docs/add-docstring, origin/docs/add-docstring) fix: แก้ add ที่บวกเกิน 1
* 05b78be docs:เพิ่ม docstring ให้ add
*   c16f5be (origin/main, origin/HEAD, main) Merge pull request #9 from Xadisakwo/feature/maximum
|\
| *   efa2924 Merge branch 'main' of https://github.com/Xadisakwo/devops-lab06-team3 into feature/maximum
| |\
| |/
|/|
* |   b15cea6 Merge pull request #10 from Xadisakwo/feature/percent
|\ \
| * \   1606250 Merge branch 'main' of https://github.com/Xadisakwo/devops-lab06-team3 into feature/percent
| |\ \
| |/ /
|/| |
* | |   1ef434c Merge pull request #6 from Xadisakwo/feature/average
|\ \ \
| * \ \   0c70679 (origin/feature/average, feature/average) Merge branch 'main' of https://github.com/Xadisakwo/devops-lab06-team3 into feature/average
| |\ \ \
| |/ / /
|/| | |
* | | |   d67c1dc Merge pull request #3 from Xadisakwo/feature/factorial
|\ \ \ \
| * | | | ac56507 feat: เพิ่มฟังก์ชัน factorial พร้อมเทสต์
:
* cfe5cca (HEAD -> docs/add-docstring, origin/docs/add-docstring) fix: แก้ add ที่บวกเกิน 1
* 05b78be docs:เพิ่ม docstring ให้ add
*   c16f5be (origin/main, origin/HEAD, main) Merge pull request #9 from Xadisakwo/feature/maximum
|\
| *   efa2924 Merge branch 'main' of https://github.com/Xadisakwo/devops-lab06-team3 into feature/maximum
| |\
| |/
|/|
* |   b15cea6 Merge pull request #10 from Xadisakwo/feature/percent
|\ \
| * \   1606250 Merge branch 'main' of https://github.com/Xadisakwo/devops-lab06-team3 into feature/percent
| |\ \
| |/ /
|/| |
* | |   1ef434c Merge pull request #6 from Xadisakwo/feature/average
|\ \ \
| * \ \   0c70679 (origin/feature/average, feature/average) Merge branch 'main' of https://github.com/Xadisakwo/devops-lab06-team3 into feature/average
| |\ \ \
| |/ / /
|/| | |
* | | |   d67c1dc Merge pull request #3 from Xadisakwo/feature/factorial
|\ \ \ \
| * | | | ac56507 feat: เพิ่มฟังก์ชัน factorial พร้อมเทสต์
| | * | | 8c6534c feat: เพิ่มฟังก์ชัน average พร้อมเทสต์
| |/ / /
|/| | |
| | * | bdcc1d5 feat: เพิ่มฟังก์ชัน percent พร้อมเทสต์
| |/ /
|/| |
| | * 66e13c2 feat: เพิ่มฟังก์ชัน maximum พร้อมเทสต์
| |/
|/|
* |   c1a5874 Merge pull request #2 from Xadisakwo/ci/add-workflow
|\ \
| |/
|/|
| * 756dcb3 ci: เพิ่ม workflow รัน pytest อัตโนมัติ
|/
* 6873287 chore: เริ่มโปรเจกต์ calculator พร้อมเทสต์ pytest
* dc9ff5c Initial commit
    11  Xadisakwo
     4  Suwanee Srimusnthong
     4  adisakwo-cloud
     4  thanakiadp-boop
     3  Chanatip Nualprachak

