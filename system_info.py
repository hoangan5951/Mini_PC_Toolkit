import platform


def lay_thong_tin():
    thong_tin = {
        "Tên thiết bị": platform.node(),
        "Hệ điều hành": platform.system(),
        "Phiên bản hệ điều hành": (
            f"{platform.system()} ({platform.version()})"
        ),
        "CPU": platform.processor(),
        "Kiến trúc": platform.architecture()[0],
        "Phiên bản Python": platform.python_version(),
    }

    return thong_tin