import timeit
def make_logs():
    return [
        ["VT1024", 470],  
        ["VT1024", 485],  
        ["VT2048", 510],  
        ["VT1024", 530],  
        ["VT3001", 615],  
        ["VT3001", 725],  
        ["VT1024", 720],  
        ["VT4096", 810],  
    ]
def make_big_logs(n):
    logs = []
    for i in range(n):
        phut = (i * 1440) // n
        ma = f"VT{(i % 5000) + 1:04d}"
        logs.append([ma, phut])
    return logs
def chuan_hoa_ma_the(ma):
    return ma.strip().upper()
def kiem_tra_ma_the(ma):
    ma_chuan = chuan_hoa_ma_the(ma)
    if len(ma_chuan) != 6:
        return False
    if ma_chuan[:2] != "VT":
        return False
    return ma_chuan[2:].isdigit()
def phan_tich_gio_hh_mm(chuoi_gio):
    chuoi_gio = chuoi_gio.strip()
    if len(chuoi_gio) != 5 or chuoi_gio[2] != ":":
        return None
    gio_str = chuoi_gio[:2]
    phut_str = chuoi_gio[3:]
    if not (gio_str.isdigit() and phut_str.isdigit()):
        return None
    gio = int(gio_str)
    phut = int(phut_str)
    if gio < 0 or gio > 23 or phut < 0 or phut > 59:
        return None
    return gio * 60 + phut
def phut_sang_hh_mm(tong_phut):
    gio = tong_phut // 60
    phut = tong_phut % 60
    return f"{gio:02d}:{phut:02d}"
def lay_luot_gan_nhat(logs, k):
    if k <= 0 or len(logs) == 0:
        return []
    bat_dau = len(logs) - 1
    ket_thuc = max(-1, len(logs) - k - 1)
    ket_qua = []
    for i in range(bat_dau, ket_thuc, -1):
        ket_qua.append(logs[i])
    return ket_qua
def ghi_luot_quet(logs, ma_the, chuoi_gio):
    if not kiem_tra_ma_the(ma_the):
        return False, "Loi: Ma the phai gom VT va 4 chu so"
    phut_moi = phan_tich_gio_hh_mm(chuoi_gio)
    if phut_moi is None:
        return False, "Loi: Gio quet phai co dang HH:MM tu 00:00 den 23:59"
    if len(logs) > 0:
        phut_cuoi = logs[-1][1]
        if phut_moi < phut_cuoi:
            gio_cuoi_str = phut_sang_hh_mm(phut_cuoi)
            return False, f"Loi: Gio quet khong duoc som hon luot truoc ({gio_cuoi_str})"
    ma_chuan = chuan_hoa_ma_the(ma_the)
    logs.append([ma_chuan, phut_moi])
    return True, f"Da ghi luot quet {ma_chuan} luc {phut_sang_hh_mm(phut_moi)}."
def dem_luot_theo_the(logs, ma_the):
    ma_chuan = chuan_hoa_ma_the(ma_the)
    dem = 0
    for ban_ghi in logs:
        if ban_ghi[0] == ma_chuan:
            dem += 1
    return dem
def gio_dong_nhat(logs):
    if len(logs) == 0:
        return None, 0
    dem_theo_gio = [0] * 24
    for ban_ghi in logs:
        phut = ban_ghi[1]
        gio = phut // 60
        if 0 <= gio < 24:
            dem_theo_gio[gio] += 1
    gio_tot_nhat = 0
    so_luot_lon_nhat = dem_theo_gio[0]
    for gio in range(1, 24):
        if dem_theo_gio[gio] > so_luot_lon_nhat:
            so_luot_lon_nhat = dem_theo_gio[gio]
            gio_tot_nhat = gio

    return gio_tot_nhat, so_luot_lon_nhat
def benchmark():
    kich_thuoc = [20000, 40000, 80000]
    ket_qua = []
    truoc_dem = None
    truoc_gio = None

    for n in kich_thuoc:
        du_lieu = make_big_logs(n)

        t_dem_sec = timeit.timeit(
            stmt=lambda: dem_luot_theo_the(du_lieu, "VT9999"),
            number=1,
        )
        t_gio_sec = timeit.timeit(
            stmt=lambda: gio_dong_nhat(du_lieu),
            number=1,
        )
        ms_dem = t_dem_sec * 1000.0
        ms_gio = t_gio_sec * 1000.0
        ti_le_dem = None if truoc_dem is None or truoc_dem == 0 else ms_dem / truoc_dem
        ti_le_gio = None if truoc_gio is None or truoc_gio == 0 else ms_gio / truoc_gio
        ket_qua.append((n, ms_dem, ti_le_dem, ms_gio, ti_le_gio))
        truoc_dem = ms_dem
        truoc_gio = ms_gio
    return ket_qua
