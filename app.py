import os
import pandas as pd
import datetime
import pyreadline3 as readline

# Waktu sekarang
datt = datetime.datetime.now()

# Warna terminal
class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

cwd = os.getcwd()
print(f"Current directory: {cwd}")

# Membaca file data.csv
df_path = os.path.join(cwd, "data.csv")
df = pd.read_csv(df_path, encoding='utf-8')


def find():
    try:
        print("Kode[1]  - Nama item[2]  -  Harga pokok[3]  -  Harga jual[4]  -  Jumlah[5]")
        cri = str(input("Pilih: "))
        klm = ""
        if cri == '1':
            klm = "Kode"
        elif cri == '2':
            klm = "Nama item"
        elif cri == '3':
            klm = "Harga pokok"
        elif cri == '4':
            klm = "Harga jual"
        elif cri == '5':
            klm = "Jumlah"

        if cri in ['3', '4', '5']:
            fd = int(input("Cari: "))
        else:
            fd = str(input("Cari: "))

        print(f"\n============={fd}============")
        for l in range(len(df[klm])):
            val = df[klm][l]
            if (isinstance(val, str) and fd in val) or (not isinstance(val, str) and val == fd):
                if klm == "Nama item":
                    print(f"{bcolors.WARNING}[{l}] {val}{bcolors.ENDC}")
                    print(f"Jumlah: {df['Jumlah'][l]}     Harga pokok: {df['Harga pokok'][l]}     Harga jual: {df['Harga jual'][l]}")
                else:
                    print(f"{bcolors.WARNING}[{l}] {val}{bcolors.ENDC}  =  {df['Nama item'][l]}")
                    print(f"Jumlah: {df['Jumlah'][l]}     Harga pokok: {df['Harga pokok'][l]}     Harga jual: {df['Harga jual'][l]}")
        print("======================\n")
    except Exception as e:
        print("\nError:", e, "\n")


def show():
    print("\n================ data =================")
    print(df)
    print("===================\n")


def select():
    hari = datetime.datetime.now().strftime("%d-%m-%y")
    # Format waktu aman untuk filename (ganti ':' dengan '-')
    dat = [datetime.datetime.now().strftime("%H-%M-%S")]

    date2, nsp2, hpsp2, hsp2, jsp2, tsp2, tspp2, ktn2 = [], [], [], [], [], [], [], []
    y = 'y'

    while y.lower() == 'y':
        idx = int(input("Index: "))
        print(f"{df['Nama item'][idx]}  J:{df['Jumlah'][idx]:,}  Hp:{df['Harga pokok'][idx]:,}  Hj:{df['Harga jual'][idx]:,}")
        jml = int(input("Jumlah: "))
        if jml > df['Jumlah'][idx]:
            print(f"{bcolors.WARNING}Tidak cukup{bcolors.ENDC}")
            y = str(input("Tambah? (y/n): "))
        else:
            df['Jumlah'][idx] -= jml
            nsp2.append(df['Nama item'][idx])
            hpsp2.append(df['Harga pokok'][idx])
            hsp2.append(df['Harga jual'][idx])
            jsp2.append(jml)
            tsp2.append(df['Harga jual'][idx] * jml)
            tspp2.append(df['Harga pokok'][idx] * jml)
            ktn2.append((df['Harga jual'][idx] - df['Harga pokok'][idx]) * jml)
            date2.append(datetime.datetime.now().strftime("%H-%M-%S"))
            y = str(input("Tambah? (y/n): "))

    # Ringkasan belanja
    print()
    for l in range(len(nsp2)):
        print(f"- {nsp2[l]}\n  {jsp2[l]:,} x {hsp2[l]:,}    Rp{tsp2[l]:,}")

    ttm2 = sum(tsp2)
    print(f"Total: Rp{ttm2:,}")
    byr = int(input("Bayar: "))

    # Dataframe transaksi
    dfr = pd.DataFrame({
        'Waktu': date2,
        'Nama item': nsp2,
        'Harga pokok': hpsp2,
        'Harga jual': hsp2,
        'Jumlah': jsp2,
        'Total': tsp2,
        'Total dlm pokok': tspp2,
        'Keuntungan': ktn2
    })

    # Simpan CSV harian
    data_dir = os.path.join(cwd, "data")
    if not os.path.exists(data_dir):
        os.mkdir(data_dir)
    file_hari = os.path.join(data_dir, f"data_{hari}.csv")
    if os.path.exists(file_hari):
        dfr.to_csv(file_hari, mode='a', header=False, index=False, encoding='utf-8')
    else:
        dfr.to_csv(file_hari, mode='w', index=False, encoding='utf-8')

    # Simpan struk
    struk_dir = os.path.join(cwd, "struk")
    if not os.path.exists(struk_dir):
        os.mkdir(struk_dir)
    struk_hari_dir = os.path.join(struk_dir, f"struk_{hari}")
    if not os.path.exists(struk_hari_dir):
        os.mkdir(struk_hari_dir)
    file_struk = os.path.join(struk_hari_dir, f"struk_{dat[0]}.csv")

    df1 = pd.DataFrame({'Item': nsp2, 'Harga': hsp2, 'Satuan': jsp2, 'Total': tsp2})
    df2 = pd.DataFrame({
        'Waktu': dat,
        'Total keseluruhan': f'Rp{ttm2:,}',
        'Bayar': f'Rp{byr:,}',
        'Kembalian': f'Rp{byr-ttm2:,}'
    })

    df1.to_csv(file_struk, mode='w', index=False, encoding='utf-8')
    df2.to_csv(file_struk, mode='a', index=False, encoding='utf-8')

    # Simpan history harian
    history_dir = os.path.join(cwd, "history")
    if not os.path.exists(history_dir):
        os.mkdir(history_dir)
    history_file = os.path.join(history_dir, f"history_{hari}.txt")

    with open(history_file, "a") as f:
        f.write(f"===== Struk =====\n{dat[0]}\n")
        for l in range(len(nsp2)):
            f.write(f"- {nsp2[l]}\n  {jsp2[l]:,} x {hsp2[l]:,}    Rp{tsp2[l]:,}\n")
        f.write(f"Total harga: Rp{ttm2:,}\nBayar: Rp{byr:,}\nKembalian: Rp{byr-ttm2:,}\n===================\n\n")

    # Simpan log ke tes.txt
    with open(os.path.join(cwd, 'tes.txt'), 'a') as f:
        f.write(f"{datt}\nTransaksi selesai.\n\n")

    # Simpan perubahan data.csv jika ingin
    sv = str(input("Save perubahan data? (y/n): "))
    if sv.lower() == 'y':
        df.to_csv(df_path, mode='w', index=False, encoding='utf-8')


def menu():
    print("[1] Find\n[2] Show\n[3] Select\n[4] Save\n[5] Exit")
    query = str(input("Pilih: "))
    if query == '1':
        find()
    elif query == '2':
        show()
    elif query == '3':
        select()
    elif query == '4':
        df.to_csv(df_path, mode='w', index=False, encoding='utf-8')
    elif query == '5':
        exit()


while True:
    menu()
