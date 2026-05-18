print (" -- EMERGENCY TRIAGE SYSTEM -- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
#if heart_rate > 100:
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
# elif heart_rate > 120:
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")

# phải đổi lại thứ tự của th1 và th2 vì nếu heart_rate là 135, dù lớn hơn 120 nhưng không chạy ra RED vì th1 là > 100 chạy trước đã thỏa mãn
# vì vậy sẽ chạy ra YELLOW