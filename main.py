import tkinter as tk

from folder_analyzer import chon_thu_muc, hien_thi_dung_luong, phan_tich
from performance import dung_cap_nhat, hien_thi_hieu_nang
from system_info import lay_thong_tin
from system_status import trang_thai_he_thong

#=====
#Tao cua so chinh
cua_so = tk.Tk()

cua_so.title('PC Toolkit') 
cua_so.geometry('900x600') 
cua_so.minsize(750, 500) 

cua_so.configure(bg='#17191F') 

tieu_de = tk.Label(cua_so, 
                   text='PC Toolkit', 
                   font=('Arial', 24, 'bold'), 
                   bg='#17191F', 
                   fg='#FFFFFF')

tieu_de.pack(pady=25)

mo_ta = tk.Label(cua_so, 
                 text='Chào mừng bạn đến với PC Toolkit! Đây là một công cụ hỗ trợ bạn kiểm tra và quản lý máy tính của mình.', 
                 font=('Segoe UI', 14), 
                 bg='#17191F', 
                 fg='#A0A5B0', 
                 wraplength=800, 
                 justify='center')

mo_ta.pack(pady=10)
#=====

#=====
#Menu
menu = tk.Frame(cua_so, bg='#20232B', width=220)
menu.pack(side='left', fill='y')
menu.pack_propagate(False) #ko cho menu thay doi kich thuoc tu dong
ten_ung_dung = tk.Label(menu, 
                        text='PC Toolkit', 
                        font=('Arial', 18, 'bold'), 
                        bg='#20232B', 
                        fg='#FFFFFF', 
                        justify='left'
                        )
ten_ung_dung.pack(anchor='w', padx=20, pady=30)
#=====

#=====
#Noi dung
noi_dung = tk.Frame(cua_so, bg='#17191F')

noi_dung.pack(side='right', 
              fill='both', 
              expand=True
              )

tieu_de_noi_dung = tk.Label(noi_dung, 
                            text='Chào mừng bạn đến với PC Toolkit', 
                            font=('Arial', 20, 'bold'), 
                            bg='#17191F', 
                            fg='#FFFFFF'
                            )

tieu_de_noi_dung.pack(anchor='w', padx=30, pady=(35, 10))

mo_ta_noi_dung = tk.Label(
    noi_dung, 
    text='Ứng dụng hỗ trợ kiểm tra và quản lý máy tính', 
    font=('Segoe UI', 11), 
    bg='#17191F', 
    fg='#A0A5B0', 
    wraplength=600, 
    justify='left')
mo_ta_noi_dung.pack(anchor='w', padx=30)

khung_bao = tk.Frame(noi_dung, bg='#17191F')
khung_bao.pack(
    fill='both',
    expand=True,
    padx=30, 
    pady=20
    )

canvas = tk.Canvas(
    khung_bao,
    bg='#17191F',
    highlightthickness=0
)
canvas.pack(side='left', fill='both', expand=True)

thanh_cuon = tk.Canvas(
    khung_bao,
    width=12,
    bg='#17191F',
    highlightthickness=0
)

def cap_nhat_thanh_cuon(dau, cuoi):
    dau = float(dau)
    cuoi = float(cuoi)
    
    if dau <= 0 and cuoi >= 1:
        thanh_cuon.pack_forget()
        thanh_cuon.delete('all')
        return
    
    if not thanh_cuon.winfo_ismapped():
        thanh_cuon.pack(side='right', fill='y')
        thanh_cuon.update_idletasks()
    chieu_cao = thanh_cuon.winfo_height()
    
    if chieu_cao <= 1:
        return
    y1 = dau*chieu_cao
    y2 = cuoi*chieu_cao
    
    if y2-y1 < 25:
        y2 = min(y1+25, chieu_cao)
    thanh_cuon.delete('all')
    thanh_cuon.create_rectangle(
        3, y1, 9, y2,
        fill='#555B68',
        outline=''
    )
    
def keo_thanh_cuon(event):
    chieu_cao = thanh_cuon.winfo_height()
    
    if chieu_cao > 0:
        vi_tri = event.y / chieu_cao
        canvas.yview_moveto(max(0, min(1, vi_tri)))

thanh_cuon.bind('<Button-1>', keo_thanh_cuon)
thanh_cuon.bind('<B1-Motion>', keo_thanh_cuon)

canvas.configure(yscrollcommand=cap_nhat_thanh_cuon)


khung_thong_tin = tk.Frame(canvas, bg='#17191F')

canvas_window = canvas.create_window(
    (0, 0),
    window=khung_thong_tin,
    anchor='nw'
    )

def cap_nhat_vung_cuon(event=None):
    def cap_nhat():
        canvas.configure(scrollregion=canvas.bbox('all'))
        dau, cuoi = canvas.yview()
        cap_nhat_thanh_cuon(dau, cuoi)
    canvas.after_idle(cap_nhat)
        
def cap_nhat_chieu_rong(event):
    canvas.itemconfigure(canvas_window, width=event.width)
    cap_nhat_vung_cuon()
    
def cuon_chuot(event):
    canvas.yview_scroll(int(-1*(event.delta/120)), 'units')
    
khung_thong_tin.bind('<Configure>', cap_nhat_vung_cuon)
canvas.bind('<Configure>', cap_nhat_chieu_rong)
canvas.bind_all('<MouseWheel>', cuon_chuot)
#=====

#=====
#hien thi noi dung
def hien_thi_noi_dung(tieu_de, mo_ta):
    tieu_de_noi_dung.config(text=tieu_de)
    mo_ta_noi_dung.config(text=mo_ta)
    dung_cap_nhat()
    
    #xoa noi dung cu
    for widget in khung_thong_tin.winfo_children():
        widget.destroy()
        
    #Hien thi thong tin he thong
    if tieu_de == 'Thông tin hệ thống':
        data = lay_thong_tin()
        
        for ten, gia_tri in data.items():
            nhan = tk.Frame(khung_thong_tin, bg='#20232B')
            nhan.pack(fill='x', pady=5)
            
            nhan_ten = tk.Label(
                nhan, 
                text=ten, 
                font=('Segoe UI', 11, 'bold'), 
                bg='#20232B', 
                fg='#A0A5B0', 
                anchor='w'
                )
            nhan_ten.pack(anchor='w', padx=15, pady=(10, 2))
            
            nhan_gia_tri = tk.Label(
                nhan,
                text=str(gia_tri),
                font=("Segoe UI", 11),
                bg='#20232B',
                fg='#FFFFFF',
                anchor='w',
                justify='left',
                wraplength=550
            )
            nhan_gia_tri.pack(anchor='w', padx=15, pady=(2, 10))
            
    elif tieu_de == 'Theo dõi hiệu năng':
        hien_thi_hieu_nang(khung_thong_tin)
           
    elif tieu_de == 'Phân tích thư mục':
        
        button = tk.Button(
            khung_thong_tin,
            text='Chọn thư mục',
            font=('Segoe UI', 11, 'bold'),
            bg='#35C6F4',
            fg='#17191F',
            activebackground='#28A8D0',
            relief='flat',
            padx=15,
            pady=8,
            command=lambda: thuc_hien_phan_tich(nhan_ket_qua)
        )
        button.pack(fill='both', anchor='w', pady=10)
        
        nhan_ket_qua =  tk.Label(
            khung_thong_tin,
            text='Chưa chọn thư mục',
            font=('Segoe UI', 11),
            bg='#20232B',
            fg='#FFFFFF',
            justify='left',
            anchor='w',
            wraplength=550,
            padx=15,
            pady=15
        )
        nhan_ket_qua.pack(fill='x', pady=10)
    
    elif tieu_de == 'Trạng thái hệ thống':
        data = trang_thai_he_thong()
        
        for ten, gia_tri in data.items():
            nhan = tk.Frame(khung_thong_tin, bg='#20232B')
            nhan.pack(fill='x', pady=5)
            
            nhan_ten = tk.Label(
                nhan, 
                text=ten, 
                font=('Segoe UI', 11, 'bold'), 
                bg='#20232B', 
                fg='#A0A5B0', 
                anchor='w'
                )
            nhan_ten.pack(anchor='w', padx=15, pady=(10, 2))
            
            nhan_gia_tri = tk.Label(
                nhan,
                text=str(gia_tri),
                font=("Segoe UI", 11),
                bg='#20232B',
                fg='#FFFFFF',
                anchor='w',
                justify='left',
                wraplength=550
            )
            nhan_gia_tri.pack(anchor='w', padx=15, pady=(2, 10))
            
    canvas.yview_moveto(0)
    cap_nhat_vung_cuon()
#=====

#=====
#Folder_analyzer
def thuc_hien_phan_tich(nhan_ket_qua):
    duong_dan = chon_thu_muc()
    if not duong_dan:
        return
    
    tong_file, tong_dung_luong = phan_tich(duong_dan)
    ket_qua = (
        f'Thư mục {duong_dan} \n \n'
        f'Tổng số file: {tong_file} \n'
        f'Dung lượng: {hien_thi_dung_luong(tong_dung_luong)}'
    )
    nhan_ket_qua.config(text=ket_qua)
#=====

#=====
#Tao cac nut trong chuc nang
danh_sach_chuc_nang = [
    ('Thông tin hệ thống', 'Xem thông tin máy tính và hệ điều hành.'),
    ('Theo dõi hiệu năng', 'Theo dõi CPU, RAM và dung lượng ổ đĩa.'),
    ('Phân tích thư mục', 'Kiểm tra số lượng tệp và dung lượng thư mục.'),
    ('Trạng thái hệ thống', 'Xem thời gian hoạt động và tình trạng pin.')
]

for ten_chuc_nang, mo_ta in danh_sach_chuc_nang:
    nut = tk.Button(
        menu, 
        text=ten_chuc_nang, 
        font=('Segoe UI', 10), 
        bg='#20232B', 
        fg='#DCE0E8', 
        activebackground='#303541', 
        activeforeground='#FFFFFF', 
        relief='flat', 
        justify='left', 
        anchor='w', 
        padx=20, 
        pady=10, 
        command=lambda t=ten_chuc_nang, m=mo_ta: hien_thi_noi_dung(t, m))
    
    nut.pack(fill='x', 
             padx=10, 
             pady=5)

#=====

#=====
#Chay chuong trinh
cua_so.mainloop()
#=====