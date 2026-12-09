
import os
import tkinter as tk

import psutil

ma_after = None
cac_thanh = {}
cac_nhan = {}


def hieu_nang():
    return {
        'CPU': psutil.cpu_percent(interval=None),
        'RAM': psutil.virtual_memory().percent,
        'Ổ đĩa': psutil.disk_usage(os.path.abspath(os.sep)).percent
    }


def dung_cap_nhat():
    global ma_after

    if ma_after is not None:
        try:
            khung = cac_thanh.get('khung')
            if khung and khung.winfo_exists():
                khung.after_cancel(ma_after)
        except tk.TclError:
            pass

        ma_after = None

def cap_nhat_hieu_nang(khung):
    global ma_after

    if not khung.winfo_exists():
        return

    data = hieu_nang()

    for ten, gia_tri in data.items():
        thanh = cac_thanh[ten]

        chieu_rong = thanh.winfo_width()
        chieu_cao = thanh.winfo_height()

        thanh.delete('all')

        thanh.create_rectangle(
            0, 0, chieu_rong, chieu_cao,
            fill='#30343F',
            outline=''
        )

        thanh.create_rectangle(
            0, 0, chieu_rong * gia_tri / 100, chieu_cao,
            fill='#00C2FF',
            outline=''
        )

        cac_nhan[ten].config(text=f'{gia_tri:.1f}%')

    ma_after = khung.after(
        1000,
        lambda: cap_nhat_hieu_nang(khung)
    )

def hien_thi_hieu_nang(khung):
    dung_cap_nhat()

    cac_thanh.clear()
    cac_nhan.clear()

    cac_thanh['khung'] = khung

    for ten in ['CPU', 'RAM', 'Ổ đĩa']:
        nhan = tk.Frame(khung, bg='#20232B')
        nhan.pack(fill='x', pady=5)

        nhan_ten = tk.Label(
            nhan,
            text=ten,
            font=('Segoe UI', 11, 'bold'),
            bg='#20232B',
            fg='#A0A5B0'
        )
        nhan_ten.pack(anchor='w', padx=15, pady=(10, 2))

        thanh = tk.Canvas(
            nhan,
            height=14,
            bg='#30343F',
            highlightthickness=0 
        )
        thanh.pack(fill='x', padx=15, pady=5)

        nhan_gia_tri = tk.Label(
            nhan,
            text='0.0%',
            font=('Segoe UI', 10),
            bg='#20232B',
            fg='#FFFFFF'
        )
        nhan_gia_tri.pack(anchor='e', padx=15, pady=(0, 10))

        cac_thanh[ten] = thanh
        cac_nhan[ten] = nhan_gia_tri

    khung.after(100, lambda: cap_nhat_hieu_nang(khung))