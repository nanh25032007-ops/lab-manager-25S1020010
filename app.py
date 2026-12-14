MUC_PHAT = 1000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]


def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is not None:
                return False
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True
    return False


def xem_dang_muon():
    dang_muon = [tb for tb in thiet_bi if tb["nguoi_muon"] is not None]
    for tb in dang_muon:
        print(
            f"Mã: {tb['ma']} | Tên: {tb['ten']} | "
            f"Người mượn: {tb['nguoi_muon']} | Số ngày: {tb['so_ngay']}"
        )
    return len(dang_muon)


def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return -1
            so_ngay_tre = so_ngay_giu - tb["so_ngay"]
            tien_phat = so_ngay_tre * MUC_PHAT if so_ngay_tre > 0 else 0
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0
            return tien_phat
    return -1


if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")
