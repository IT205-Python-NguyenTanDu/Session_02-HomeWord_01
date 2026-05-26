print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

#Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN  - Stable. Please wait in the lobby.")

    print("Triage process completed.")

#Khi thực thi với heart_rate là 135 là cảnh báo đỏ nhưng khi chạy thì lại là màu vàng
#Do khi if thực thi thì nó sẽ chạy từ trên xuống dưới khi có lệnh thỏa mãn điều kiện thì sẽ không xét những điều kiện sau
#Lỗi của code là để cảnh báo vàng lên trước cảnh báo đỏ trong khi điều kiện của đỏ lớn hơn điều kiện của vàng