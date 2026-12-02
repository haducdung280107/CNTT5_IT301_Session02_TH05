from quet_the import (
    benchmark,
    chuan_hoa_ma_the,
    dem_luot_theo_the,
    ghi_luot_quet,
    gio_dong_nhat,
    kiem_tra_ma_the,
    lay_luot_gan_nhat,
    make_logs,
    phut_sang_hh_mm,
)
def xu_ly_chuc_nang_1(logs):
    nhap_k = input("So luot can xem: ").strip()
    if not nhap_k.isdigit() or int(nhap_k) <= 0:
        print("Loi: So luot phai la so nguyen duong")
        return
    k = int(nhap_k)
    ds_gan_nhat = lay_luot_gan_nhat(logs, k)
    for i in range(len(ds_gan_nhat)):
        ma_the, phut = ds_gan_nhat[i]
        print(f"{i + 1}. {phut_sang_hh_mm(phut)} | {ma_the}")
def xu_ly_chuc_nang_2(logs):
    ma_the = input("Ma the: ")
    chuoi_gio = input("Gio quet (HH:MM): ")
    _, thong_bao = ghi_luot_quet(logs, ma_the, chuoi_gio)
    print(thong_bao)
def xu_ly_chuc_nang_3(logs):
    print("1. So luot cua mot the  2. Gio dong nhat")
    chon = input("Chon tra cuu: ").strip()
    if chon == "1":
        ma_the = input("Ma the: ")
        if not kiem_tra_ma_the(ma_the):
            print("Loi: Ma the phai gom VT va 4 chu so")
            return
        ma_chuan = chuan_hoa_ma_the(ma_the)
        so_luot = dem_luot_theo_the(logs, ma_chuan)
        print(f"The {ma_chuan} quet {so_luot} luot.")
    elif chon == "2":
        gio, so_luot = gio_dong_nhat(logs)
        if gio is None:
            print("Nhat ky chua co luot quet nao.")
            return
        khung_gio = f"{gio:02d}:00-{gio:02d}:59"
        print(f"Gio dong nhat: {khung_gio} voi {so_luot} luot.")
    else:
        print("Lua chon khong hop le.")
def xu_ly_chuc_nang_4():
    print("n | dem luot mot the (ms) | gio dong nhat (ms)")
    dong_kq = benchmark()
    for n, ms_dem, ti_le_dem, ms_gio, ti_le_gio in dong_kq:
        if ti_le_dem is None:
            cot_dem = f"{ms_dem:.2f}"
        else:
            cot_dem = f"{ms_dem:.2f} (x{ti_le_dem:.1f})"
        if ti_le_gio is None:
            cot_gio = f"{ms_gio:.2f}"
        else:
            cot_gio = f"{ms_gio:.2f} (x{ti_le_gio:.1f})"
        print(f"{n} | {cot_dem} | {cot_gio}")
def main():
    logs = make_logs()
    while True:
        print("\n===== VIETTEL TOWER - NHAT KY QUET THE =====")
        print("1. Xem cac luot quet gan nhat")
        print("2. Ghi luot quet moi")
        print("3. Tra cuu")
        print("4. Do hieu nang")
        print("5. Thoat")
        lua_chon = input("Chon chuc nang (1-5): ").strip()
        if lua_chon == "1":
            xu_ly_chuc_nang_1(logs)
        elif lua_chon == "2":
            xu_ly_chuc_nang_2(logs)
        elif lua_chon == "3":
            xu_ly_chuc_nang_3(logs)
        elif lua_chon == "4":
            xu_ly_chuc_nang_4()
        elif lua_chon == "5":
            print("Da luu nhat ky. Tam biet!")
            break
        else:
            print("Lua chon khong hop le, vui long nhap so tu 1 den 5.")
if __name__ == "__main__":
    main()