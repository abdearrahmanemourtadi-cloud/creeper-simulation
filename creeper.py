import os
import time

# كود محاكاة فيروس كريبر التاريخي
def start_creeper():
    while True:
        os.system('cls') # لتنظيف الشاشة
        print("\n\n    =========================================")
        print("      I'M THE CREEPER : CATCH ME IF YOU CAN!")
        print("    =========================================\n\n")
        time.sleep(1) # يظهر كل ثانية واحدة

if __name__ == "__main__":
    try:
        start_creeper()
    except KeyboardInterrupt:
        print("\n[!] تم إيقاف النظام.. أهلاً بك في عالم البرمجة.")
