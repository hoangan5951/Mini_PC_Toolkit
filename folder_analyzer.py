import os
from tkinter import filedialog


def chon_thu_muc():
    thu_muc = filedialog.askdirectory(title='Chọn file phân tích')
    return thu_muc

def phan_tich(duong_dan):
    tong_file = 0
    tong_dung_luong = 0
    
    for thu_muc, thu_muc_con, cac_file in os.walk(duong_dan):
        for ten_file in cac_file:
            duong_dan_file = os.path.join(thu_muc,ten_file)
            
            try:
                tong_dung_luong += os.path.getsize(duong_dan_file)
                tong_file += 1
            except OSError:
                continue 
            
    return tong_file, tong_dung_luong

def hien_thi_dung_luong(dung_luong):
    if dung_luong >= 1024**3:
        return f'{dung_luong/(1024**3):.2f} GB'
    return f'{dung_luong/(1024**2):.2f} MB'