import datetime

import psutil


def thoi_gian_hoat_dong():
    thoi_gian_khoi_dong = psutil.boot_time()
    hien_tai = datetime.datetime.now().timestamp()
    giay = int(hien_tai - thoi_gian_khoi_dong)
    ngay = giay//86400
    gio = (giay%86400)//3600
    phut = (giay%86400%3600)//60
    return f'{ngay} ngày {gio} giờ {phut} phút'

def pin():
    pin = psutil.sensors_battery()
    
    if pin is None:
        return 'Không nhận dạng được pin'
    
    trang_thai = 'Đang sạc' if pin.power_plugged else 'Không sạc'
    return f'{pin.percent:.0f}% - {trang_thai}'

def thoi_gian_hien_tai():
    return datetime.datetime.now().strftime('%H:%M:%S - %d/%m/%Y')

def trang_thai_he_thong():
    return{
        'Thời gian hoạt động': thoi_gian_hoat_dong(),
        'Tình trạng pin': pin(),
        'Thời gian hiện tại': thoi_gian_hien_tai() 
    }