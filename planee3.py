import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import datetime
import random
import uuid

BASE_PRICE = 900_000  # harga dasar per tiket (IDR)
MIN_DATE = datetime.date(2025, 12, 5)  # hanya boleh memilih setelah tanggal ini

# daftar bandara (array/list)
AIRPORTS = [
    ("KNO", "Bandar Udara Kualanamu"),
    ("BTJ", "Bandar Udara Sultan Iskandar Muda"),
    ("PDG", "Bandar Udara Minangkabau"),
    ("PLM", "Bandar Udara Sultan Mahmud Badaruddin II"),
    ("PKU", "Bandar Udara Sultan Syarif Kasim II"),
    ("BTH", "Bandar Udara Hang Nadim"),
    ("TKG", "Bandar Udara Radin Inten II"),
    ("DJB", "Bandar Udara Sultan Thaha"),
    ("CGK", "Bandar Udara Soekarno-Hatta"),
    ("HLP", "Bandar Udara Halim Perdanakusuma"),
    ("SUB", "Bandar Udara Juanda"),
    ("JOG", "Bandar Udara Adisutjipto"),
    ("SOC", "Bandar Udara Adisumarmo"),
    ("SRG", "Bandar Udara Ahmad Yani"),
    ("BDO", "Bandar Udara Husein Sastranegara"),
    ("DPS", "Bandar Udara Ngurah Rai"),
    ("LOP", "Bandar Udara Internasional Lombok"),
    ("LBJ", "Bandar Udara Komodo"),
    ("KOE", "Bandar Udara El Tari"),
    ("BPN", "Bandar Udara Sultan Aji Muhammad Sulaiman"),
    ("PNK", "Bandar Udara Supadio"),
    ("BDJ", "Bandar Udara Syamsudin Noor"),
    ("PKY", "Bandar Udara Tjilik Riwut"),
    ("TRK", "Bandar Udara Juwata"),
    ("UPG", "Bandar Udara Sultan Hasanuddin"),
    ("MDC", "Bandar Udara Sam Ratulangi"),
    ("KDI", "Bandar Udara Haluoleo"),
    ("PLW", "Bandar Udara Mutiara SIS Al-Jufri"),
    ("AMQ", "Bandar Udara Pattimura"),
    ("TTE", "Bandar Udara Babullah"),
    ("SOQ", "Bandar Udara Domine Eduard Osok"),
    ("DJJ", "Bandar Udara Sentani"),
]

BANKS = [
    "Bank BCA", "Bank Mandiri", "Bank BNI", "Bank BRI",
    "Bank Syariah Indonesia (BSI)", "Bank Permata", "Bank CIMB Niaga"
]

TIMES = [
    "02:15 WIB", "05:30 WIB", "08:45 WIB", "12:00 WIB",
    "15:15 WIB", "18:30 WIB", "21:45 WIB"
]

class IanAirlinesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ian's Airlines")
        self.root.geometry('1150x700')
        self.root.configure(bg='#072b61')

        # Menyimpan data user dalam dictionary
        self.data = {
            'nama': '',
            'nik': '',
            'email': '',
            'telp': '',
            'alamat': '',
            'dari': '',
            'ke': '',
            'tanggal': '',
            'bulan': '',
            'tahun': '',
            'pukul': '',
            'jumlah_tiket': 0,
            'kursi': [],
            'voucher': '',
            'diskon': 0.0,
            'total_harga': 0,
            'bank': '',
            'nomor_tiket': ''
        }

        # Membuat frame untuk setiap halaman
        self.frames = {}
        for i in range(1, 10):
            frame = tk.Frame(self.root, bg='#072b61')
            frame.place(relwidth=1, relheight=1)
            self.frames[i] = frame

        # Build pages
        self.build_page1()
        self.build_page2()
        self.build_page3()
        self.build_page4()
        self.build_page5()
        self.build_page6()
        self.build_page7()
        self.build_page8()
        self.build_page9()

        self.show_page(1)

    def show_page(self, n):
        # hide all frames then show n
        for i, f in self.frames.items():
            f.place_forget()
        self.frames[n].place(relwidth=1, relheight=1)
        self.current_page = n

    def button_feedback_and_go(self, btn, target_page):
        # ubah warna tombol jadi hijau sebentar lalu pindah halaman
        btn.config(bg='green')
        btn.update()
        self.root.after(150, lambda: btn.config(bg='SystemButtonFace'))
        self.show_page(target_page)

    def build_header(self, parent, text):
        # header default untuk halaman selain 1
        lbl = tk.Label(parent, text=text, font=("Segoe UI Black", 18), bg='white', fg='black')
        lbl.place(relx=0.2, rely=0.03, relwidth=0.6, height=40)

    # ---------------- Page 1 -----------------
    def build_page1(self):
        f = self.frames[1]
        # PERMINTAAN: hapus "persegi panjang" di atas -> tidak memanggil build_header di halaman 1
        msg = ("SELAMAT DATANG DI IAN'S AIRLINES\nTERIMAKASIH SUDAH MEMILIH MASKAPAI PENERBANGAN KAMI!\n"
               "SILAHKAN KLIK NEXT UNTUK MENDAFTAR TERLEBIH DAHULU!")
        lbl = tk.Label(f, text=msg, font=("Segoe UI Black", 16), bg='white', fg='black', justify='center')
        lbl.place(relx=0.07, rely=0.18, relwidth=0.86, relheight=0.45)

        btn_next = tk.Button(f, text="NEXT", font=("Segoe UI", 10), width=10)
        btn_next.place(relx=0.8, rely=0.72, width=100, height=35)
        # set command with feedback
        btn_next.config(command=lambda btn=btn_next: self.button_feedback_and_go(btn, 2))

    # ---------------- Page 2 -----------------
    def build_page2(self):
        f = self.frames[2]
        self.build_header(f, "SILAHKAN ISI DATA DIRI")
        labels = ["NAMA", "NIK", "EMAIL PRIBADI", "NOMOR TELEPHONE", "ALAMAT RUMAH"]
        self.vars_page2 = {}
        y = 0.18
        for lab in labels:
            tk.Label(f, text=lab, bg='#072b61', fg='white').place(relx=0.12, rely=y, width=120, height=25)
            ent = tk.Entry(f)
            ent.place(relx=0.35, rely=y, relwidth=0.5, height=25)
            self.vars_page2[lab.lower()] = ent
            y += 0.09

        btn_prev = tk.Button(f, text="PREVIOUS")
        btn_prev.place(relx=0.12, rely=0.78, width=120, height=35)
        btn_prev.config(command=lambda btn=btn_prev: self.button_feedback_and_go(btn, 1))

        btn_next = tk.Button(f, text="NEXT")
        btn_next.place(relx=0.78, rely=0.78, width=120, height=35)
        btn_next.config(command=lambda btn=btn_next: self.validate_page2_and_next(btn))

    def validate_page2_and_next(self, btn):
        # ambil semua value
        nama = self.vars_page2['nama'].get().strip()
        nik = self.vars_page2['nik'].get().strip()
        email = self.vars_page2['email pribadi'].get().strip()
        telp = self.vars_page2['nomor telephone'].get().strip()
        alamat = self.vars_page2['alamat rumah'].get().strip()

        if not (nama and nik and email and telp and alamat):
            messagebox.showerror("Error", "Semua data harus diisi sebelum melanjutkan.")
            return
        # validasi NIK dan TELP harus angka
        if not nik.isdigit():
            messagebox.showerror("Error", "NIK harus berupa angka.")
            return
        if not telp.isdigit():
            messagebox.showerror("Error", "Nomor Telephone harus berupa angka.")
            return
        # Simpan
        self.data.update({'nama': nama, 'nik': nik, 'email': email, 'telp': telp, 'alamat': alamat})
        self.button_feedback_and_go(btn, 3)

    # ---------------- Page 3 -----------------
    def build_page3(self):
        f = self.frames[3]
        self.build_header(f, "PILIH BANDARA")
        tk.Label(f, text="DARI BANDARA", bg='#072b61', fg='white').place(relx=0.18, rely=0.25, width=120, height=25)
        tk.Label(f, text="KE BANDARA", bg='#072b61', fg='white').place(relx=0.62, rely=0.25, width=120, height=25)

        airport_names = [f"{code} - {name}" for code, name in AIRPORTS]
        self.from_var = tk.StringVar()
        self.to_var = tk.StringVar()
        cb_from = ttk.Combobox(f, values=airport_names, textvariable=self.from_var)
        cb_from.place(relx=0.18, rely=0.32, relwidth=0.28)
        cb_to = ttk.Combobox(f, values=airport_names, textvariable=self.to_var)
        cb_to.place(relx=0.62, rely=0.32, relwidth=0.28)

        # logo panah di tengah (posisi tidak diubah di permintaan ini)
        arrow_lbl = tk.Label(f, text="→", font=("Segoe UI Black", 32), bg='#072b61', fg='white')
        arrow_lbl.place(relx=0.53, rely=0.28, width=60, height=60)

        # label harga (per tiket) yang dinamis berdasarkan pilihan bandara
        self.price_info_lbl = tk.Label(f, text="Harga per tiket: -", bg='#072b61', fg='white', font=("Segoe UI", 12))
        self.price_info_lbl.place(relx=0.35, rely=0.44, relwidth=0.3, height=30)

        # bind update saat combobox dipilih
        cb_from.bind('<<ComboboxSelected>>', lambda e: self.update_price_on_page3())
        cb_to.bind('<<ComboboxSelected>>', lambda e: self.update_price_on_page3())

        btn_prev = tk.Button(f, text="PREVIOUS")
        btn_prev.place(relx=0.12, rely=0.78, width=120, height=35)
        btn_prev.config(command=lambda btn=btn_prev: self.button_feedback_and_go(btn, 2))

        btn_next = tk.Button(f, text="NEXT")
        btn_next.place(relx=0.78, rely=0.78, width=120, height=35)
        btn_next.config(command=lambda btn=btn_next: self.validate_page3_and_next(btn))

    def update_price_on_page3(self):
        dari = self.from_var.get().strip()
        ke = self.to_var.get().strip()
        if not (dari and ke):
            self.price_info_lbl.config(text="Harga per tiket: -")
            return
        # ambil kode bandara dari string "KNO - Nama"
        try:
            code_from = dari.split(' - ')[0].strip()
            code_to = ke.split(' - ')[0].strip()
        except Exception:
            self.price_info_lbl.config(text="Harga per tiket: -")
            return
        # cari index masing2 di AIRPORTS
        code_list = [c for c, n in AIRPORTS]
        if code_from not in code_list or code_to not in code_list:
            self.price_info_lbl.config(text="Harga per tiket: -")
            return

        # Jika asal == tujuan => harga Rp0
        if code_from == code_to:
            price_per_ticket = 0
            jumlah = self.data.get('jumlah_tiket', 0) or 0
            if jumlah > 0:
                total = price_per_ticket * jumlah
                teks = f"Harga per tiket: Rp{price_per_ticket:,} — Asal dan tujuan SAMA. Total: Rp{total:,}"
            else:
                teks = f"Harga per tiket: Rp{price_per_ticket:,} — Asal dan tujuan SAMA"
            self.price_info_lbl.config(text=teks)
            self.data['harga_per_tiket_rute'] = price_per_ticket
            return

        i = code_list.index(code_from)
        j = code_list.index(code_to)
        distance_factor = abs(i - j)
        # aturan harga sederhana: BASE_PRICE + 50.000 * distance_factor
        price_per_ticket = BASE_PRICE + (50_000 * distance_factor)
        # jika jumlah tiket sudah dipilih, tampilkan total
        jumlah = self.data.get('jumlah_tiket', 0) or 0
        if jumlah > 0:
            total = price_per_ticket * jumlah
            teks = f"Harga per tiket: Rp{price_per_ticket:,} — Jumlah {jumlah} => Total: Rp{total:,}"
        else:
            teks = f"Harga per tiket: Rp{price_per_ticket:,}"
        self.price_info_lbl.config(text=teks)
        # juga simpan harga per-rute ke data (dipakai nanti di checkout)
        self.data['harga_per_tiket_rute'] = price_per_ticket

    def validate_page3_and_next(self, btn):
        dari = self.from_var.get().strip()
        ke = self.to_var.get().strip()
        if not (dari and ke):
            messagebox.showerror("Error", "Pilih bandara asal dan tujuan terlebih dahulu.")
            return
        try:
            code_from = dari.split(' - ')[0].strip()
            code_to = ke.split(' - ')[0].strip()
            # **Perubahan utama**: blokir lanjut jika asal == tujuan
            if code_from == code_to:
                messagebox.showerror("Error", "Bandara asal dan tujuan tidak boleh sama. Silakan pilih bandara lain.")
                return
            # simpan
            self.data['dari'] = dari
            self.data['ke'] = ke
            # jika user belum memilih harga per-tiket (karena tidak memicu update), hitung sekali
            if self.data.get('harga_per_tiket_rute') is None or (not self.data.get('harga_per_tiket_rute') and (dari and ke) and code_from != code_to):
                self.update_price_on_page3()
        except Exception:
            messagebox.showerror("Error", "Terjadi kesalahan saat memproses bandara.")
            return

        self.button_feedback_and_go(btn, 4)

    # ---------------- Page 4 -----------------
    def build_page4(self):
        f = self.frames[4]
        self.build_header(f, "PILIH JADWAL")
        # tanggal
        tk.Label(f, text="TANGGAL", bg='#072b61', fg='white').place(relx=0.12, rely=0.18, width=120, height=25)
        tk.Label(f, text="BULAN", bg='#072b61', fg='white').place(relx=0.38, rely=0.18, width=120, height=25)
        tk.Label(f, text="TAHUN", bg='#072b61', fg='white').place(relx=0.64, rely=0.18, width=120, height=25)

        days = list(range(1, 32))
        months = list(range(1, 13))
        years = list(range(2025, 2036))

        self.day_var = tk.IntVar()
        self.month_var = tk.IntVar()
        self.year_var = tk.IntVar()
        self.time_var = tk.StringVar()

        cb_day = ttk.Combobox(f, values=days, textvariable=self.day_var)
        cb_day.place(relx=0.12, rely=0.26, relwidth=0.18, height=35)
        cb_month = ttk.Combobox(f, values=months, textvariable=self.month_var)
        cb_month.place(relx=0.38, rely=0.26, relwidth=0.18, height=35)
        cb_year = ttk.Combobox(f, values=years, textvariable=self.year_var)
        cb_year.place(relx=0.64, rely=0.26, relwidth=0.18, height=35)

        tk.Label(f, text="PUKUL", bg='#072b61', fg='white').place(relx=0.12, rely=0.38, width=120, height=25)
        cb_time = ttk.Combobox(f, values=TIMES, textvariable=self.time_var)
        cb_time.place(relx=0.12, rely=0.45, relwidth=0.25, height=35)

        btn_prev = tk.Button(f, text="PREVIOUS")
        btn_prev.place(relx=0.12, rely=0.78, width=120, height=35)
        btn_prev.config(command=lambda btn=btn_prev: self.button_feedback_and_go(btn, 3))

        btn_next = tk.Button(f, text="NEXT")
        btn_next.place(relx=0.78, rely=0.78, width=120, height=35)
        btn_next.config(command=lambda btn=btn_next: self.validate_page4_and_next(btn))

    def validate_page4_and_next(self, btn):
        try:
            d = int(self.day_var.get())
            m = int(self.month_var.get())
            y = int(self.year_var.get())
            pukul = self.time_var.get().strip()
        except Exception:
            messagebox.showerror("Error", "Pilih tanggal, bulan, tahun, dan pukul terlebih dahulu.")
            return
        try:
            chosen = datetime.date(y, m, d)
        except Exception:
            messagebox.showerror("Error", "Tanggal tidak valid.")
            return
        if chosen <= MIN_DATE:
            messagebox.showerror("Error", f"Pilih tanggal setelah {MIN_DATE.isoformat()}.")
            return
        if not pukul:
            messagebox.showerror("Error", "Pilih pukul terlebih dahulu.")
            return
        self.data.update({'tanggal': d, 'bulan': m, 'tahun': y, 'pukul': pukul})
        self.button_feedback_and_go(btn, 5)

    # ---------------- Page 5 -----------------
    def build_page5(self):
        f = self.frames[5]
        self.build_header(f, "PILIH JUMLAH TIKET")
        tk.Label(f, text="JUMLAH TIKET", bg='#072b61', fg='white').place(relx=0.12, rely=0.25, width=140, height=25)
        self.jumlah_var = tk.IntVar()
        jumlah_cb = ttk.Combobox(f, values=list(range(1, 91)), textvariable=self.jumlah_var)
        jumlah_cb.place(relx=0.35, rely=0.25, relwidth=0.3)

        btn_prev = tk.Button(f, text="PREVIOUS")
        btn_prev.place(relx=0.12, rely=0.78, width=120, height=35)
        btn_prev.config(command=lambda btn=btn_prev: self.button_feedback_and_go(btn, 4))

        btn_next = tk.Button(f, text="NEXT")
        btn_next.place(relx=0.78, rely=0.78, width=120, height=35)
        btn_next.config(command=lambda btn=btn_next: self.validate_page5_and_next(btn))

    def validate_page5_and_next(self, btn):
        try:
            j = int(self.jumlah_var.get() or 0)
        except Exception:
            j = 0
        if j <= 0:
            messagebox.showerror("Error", "Pilih jumlah tiket (1 - 90).")
            return
        self.data['jumlah_tiket'] = j
        # reset selected seats if any
        self.selected_seats = []
        self.update_seat_selection_display()
        # update price display on page3 (tampilkan total jika user kembali)
        self.update_price_on_page3()
        self.button_feedback_and_go(btn, 6)

    # ---------------- Page 6 -----------------
    def build_page6(self):
        f = self.frames[6]
        self.build_header(f, "PILIH TEMPAT DUDUK")
        self.seat_buttons = {}
        rows = ['A','B','C','D','E','F']
        cols = list(range(1,16))
        startx = 0.1
        starty = 0.2
        dx = 0.06
        dy = 0.08
        for i, r in enumerate(rows):
            for j, c in enumerate(cols):
                seat_id = f"{r}{c}"
                btn = tk.Button(f, text=seat_id, width=3, relief='raised', command=lambda s=seat_id: self.toggle_seat(s))
                btn.place(relx=startx + j*dx, rely=starty + i*dy, width=48, height=28)
                self.seat_buttons[seat_id] = btn

        tk.Label(f, text="PILIH KURSI: (pilih sesuai jumlah tiket)", bg='#072b61', fg='white').place(relx=0.12, rely=0.06)
        self.selinfo_label = tk.Label(f, text="Terpilih: 0", bg='#072b61', fg='white')
        self.selinfo_label.place(relx=0.12, rely=0.7)

        btn_prev = tk.Button(f, text="PREVIOUS")
        btn_prev.place(relx=0.12, rely=0.85, width=120, height=35)
        btn_prev.config(command=lambda btn=btn_prev: self.button_feedback_and_go(btn, 5))

        btn_next = tk.Button(f, text="NEXT")
        btn_next.place(relx=0.78, rely=0.85, width=120, height=35)
        btn_next.config(command=lambda btn=btn_next: self.validate_page6_and_next(btn))

    def toggle_seat(self, seat_id):
        # Toggle selection of a seat
        if not hasattr(self, 'selected_seats'):
            self.selected_seats = []
        if seat_id in self.selected_seats:
            self.selected_seats.remove(seat_id)
            self.seat_buttons[seat_id].config(bg='SystemButtonFace')
        else:
            if len(self.selected_seats) >= self.data.get('jumlah_tiket', 0):
                messagebox.showwarning("Info", "Jumlah kursi tidak boleh melebihi jumlah tiket.")
                return
            self.selected_seats.append(seat_id)
            self.seat_buttons[seat_id].config(bg='green')
        self.update_seat_selection_display()

    def update_seat_selection_display(self):
        cnt = len(getattr(self, 'selected_seats', []))
        self.selinfo_label.config(text=f"Terpilih: {cnt}")

    def validate_page6_and_next(self, btn):
        if len(getattr(self, 'selected_seats', [])) != self.data.get('jumlah_tiket', 0):
            messagebox.showerror("Error", "Jumlah kursi harus sesuai dengan jumlah tiket.")
            return
        self.data['kursi'] = list(self.selected_seats)
        self.button_feedback_and_go(btn, 7)

    # ---------------- Page 7 -----------------
    def build_page7(self):
        f = self.frames[7]
        self.build_header(f, "KETIK VOUCHER")
        tk.Label(f, text="VOUCHER", bg='#072b61', fg='white').place(relx=0.12, rely=0.25, width=120, height=25)
        self.voucher_entry = tk.Entry(f)
        self.voucher_entry.place(relx=0.35, rely=0.25, relwidth=0.3)

        btn_prev = tk.Button(f, text="PREVIOUS")
        btn_prev.place(relx=0.12, rely=0.78, width=120, height=35)
        btn_prev.config(command=lambda btn=btn_prev: self.button_feedback_and_go(btn, 6))

        btn_next = tk.Button(f, text="NEXT")
        btn_next.place(relx=0.78, rely=0.78, width=120, height=35)
        btn_next.config(command=lambda btn=btn_next: self.validate_page7_and_next(btn))

    def validate_page7_and_next(self, btn):
        v = self.voucher_entry.get().strip()
        disc = 0.0
        if v.lower() == 'paian':
            disc = 0.10
        elif v.lower() == 'jonathan':
            disc = 0.15
        elif v.lower() == 'situmorang':
            disc = 0.20
        # simpan
        self.data['voucher'] = v
        self.data['diskon'] = disc
        self.button_feedback_and_go(btn, 8)

    # ---------------- Page 8 -----------------
    def build_page8(self):
        f = self.frames[8]
        self.build_header(f, "PEMBAYARAN")
        self.price_label = tk.Label(f, text="TOTAL HARGA TIKETNYA ADALAH Rp0,00", bg='white', fg='black', font=("Segoe UI Black", 12))
        self.price_label.place(relx=0.15, rely=0.18, relwidth=0.7, height=80)

        tk.Label(f, text="BANK PEMBAYARAN", bg='#072b61', fg='white').place(relx=0.12, rely=0.5, width=160, height=25)
        self.bank_var = tk.StringVar()
        cb_bank = ttk.Combobox(f, values=BANKS, textvariable=self.bank_var)
        cb_bank.place(relx=0.35, rely=0.5, relwidth=0.3)

        btn_prev = tk.Button(f, text="PREVIOUS")
        btn_prev.place(relx=0.12, rely=0.78, width=120, height=35)
        btn_prev.config(command=lambda btn=btn_prev: self.button_feedback_and_go(btn, 7))

        btn_next = tk.Button(f, text="NEXT")
        btn_next.place(relx=0.78, rely=0.78, width=120, height=35)
        btn_next.config(command=lambda btn=btn_next: self.validate_page8_and_next(btn))

        # update price when page shown
        f.bind('<Map>', lambda e: self.update_price_display())

    def update_price_display(self):
        jumlah = self.data.get('jumlah_tiket', 0)
        # gunakan harga per-tiket rute jika sudah ada, jika tidak fallback ke BASE_PRICE
        price_per_ticket = self.data.get('harga_per_tiket_rute', BASE_PRICE)
        subtotal = jumlah * price_per_ticket
        diskon = subtotal * self.data.get('diskon', 0.0)
        total = int(subtotal - diskon)
        self.data['total_harga'] = total
        teks = f"TOTAL HARGA TIKETNYA ADALAH Rp{total:,}. Silahkan transfer ke NOMOR REKENING BCA : 4741329292"
        self.price_label.config(text=teks)

    def validate_page8_and_next(self, btn):
        bank = self.bank_var.get().strip()
        if not bank:
            messagebox.showerror("Error", "Pilih bank pembayaran terlebih dahulu.")
            return
        self.data['bank'] = bank
        self.button_feedback_and_go(btn, 9)

    # ---------------- Page 9 -----------------
    def build_page9(self):
        f = self.frames[9]
        self.build_header(f, "DATA TIKET")
        self.summary_text = tk.Text(f, state='disabled')
        self.summary_text.place(relx=0.12, rely=0.12, relwidth=0.76, relheight=0.68)

        btn_prev = tk.Button(f, text="PREVIOUS")
        btn_prev.place(relx=0.12, rely=0.85, width=120, height=35)
        btn_prev.config(command=lambda btn=btn_prev: self.button_feedback_and_go(btn, 8))

        btn_finish = tk.Button(f, text="FINISH")
        btn_finish.place(relx=0.78, rely=0.85, width=120, height=35)
        btn_finish.config(command=lambda btn=btn_finish: self.finish_and_print(btn))

        # update summary when shown
        f.bind('<Map>', lambda e: self.fill_summary())

    def fill_summary(self):
        # generate nomor tiket jika belum
        if not self.data.get('nomor_tiket'):
            self.data['nomor_tiket'] = uuid.uuid4().hex[:8].upper()
        # ambil harga per tiket rute atau fallback
        price_per_ticket = self.data.get('harga_per_tiket_rute', BASE_PRICE)
        jumlah = self.data.get('jumlah_tiket', 0)
        subtotal = price_per_ticket * jumlah
        diskon_pct = self.data.get('diskon', 0.0)
        diskon_nominal = int(subtotal * diskon_pct)
        total_after = int(subtotal - diskon_nominal)

        lines = [
            f"NAMA: {self.data.get('nama')}",
            f"NIK: {self.data.get('nik')}",
            f"EMAIL PRIBADI: {self.data.get('email')}",
            f"NOMOR TELEPHONE: {self.data.get('telp')}",
            f"ALAMAT RUMAH: {self.data.get('alamat')}",
            f"DARI BANDARA: {self.data.get('dari')}",
            f"KE BANDARA: {self.data.get('ke')}",
            f"TANGGAL / BULAN / TAHUN: {self.data.get('tanggal')} / {self.data.get('bulan')} / {self.data.get('tahun')}",
            f"PUKUL: {self.data.get('pukul')}",
            f"JUMLAH TIKET: {jumlah}",
            f"HARGA SATUAN (per tiket): Rp{price_per_ticket:,}",
            f"SUBTOTAL (sebelum diskon): Rp{subtotal:,}",
            f"VOUCHER: {self.data.get('voucher') or '-'}",
            f"DISKON: {int(diskon_pct*100)}% (Rp{diskon_nominal:,})",
            f"TOTAL SETELAH DISKON: Rp{total_after:,}",
            f"NOMOR TIKET: {self.data.get('nomor_tiket')}",
            f"KURSI: {', '.join(self.data.get('kursi', []))}",
            f"BANK PEMBAYARAN: {self.data.get('bank')}",
        ]
        # pastikan total_harga sinkron
        self.data['total_harga'] = total_after

        self.summary_text.config(state='normal')
        self.summary_text.delete('1.0', tk.END)
        self.summary_text.insert(tk.END, '\n'.join(lines))
        self.summary_text.config(state='disabled')

    def finish_and_print(self, btn):
        btn.config(bg='green')
        btn.update()
        messagebox.showinfo("Sukses", "Tiket berhasil dicetak")
        # reset aplikasi: hapus semua data agar bisa membuat data baru tanpa sisa
        self.reset_data()
        # kembali ke halaman 1
        self.root.after(200, lambda: self.show_page(1))

    def reset_data(self):
        """Set semua data dan tampilan GUI kembali ke keadaan awal sehingga user bisa membuat
        data/tiket baru tanpa sisa dari data sebelumnya."""
        # reset data dictionary
        self.data = {
            'nama': '', 'nik': '', 'email': '', 'telp': '', 'alamat': '',
            'dari': '', 'ke': '', 'tanggal': '', 'bulan': '', 'tahun': '', 'pukul': '',
            'jumlah_tiket': 0, 'kursi': [], 'voucher': '', 'diskon': 0.0,
            'total_harga': 0, 'bank': '', 'nomor_tiket': ''
        }
        # reset page 2 entries
        if hasattr(self, 'vars_page2'):
            for ent in self.vars_page2.values():
                try:
                    ent.delete(0, tk.END)
                except Exception:
                    pass
        # reset page 3 comboboxes and price label
        try:
            self.from_var.set('')
            self.to_var.set('')
            self.price_info_lbl.config(text="Harga per tiket: -")
            if 'harga_per_tiket_rute' in self.data:
                del self.data['harga_per_tiket_rute']
        except Exception:
            pass
        # reset page 4 date/time
        try:
            self.day_var.set(0)
            self.month_var.set(0)
            self.year_var.set(0)
            self.time_var.set('')
        except Exception:
            pass
        # reset jumlah tiket
        try:
            self.jumlah_var.set(0)
        except Exception:
            pass
        # reset seat selections and buttons
        try:
            self.selected_seats = []
            for b in getattr(self, 'seat_buttons', {}).values():
                try:
                    b.config(bg='SystemButtonFace')
                except Exception:
                    pass
            if hasattr(self, 'selinfo_label'):
                self.selinfo_label.config(text="Terpilih: 0")
        except Exception:
            pass
        # reset voucher and bank
        try:
            if hasattr(self, 'voucher_entry'):
                self.voucher_entry.delete(0, tk.END)
            if hasattr(self, 'bank_var'):
                self.bank_var.set('')
        except Exception:
            pass
        # reset price label on page 8
        try:
            self.price_label.config(text="TOTAL HARGA TIKETNYA ADALAH Rp0,00")
        except Exception:
            pass
        # clear summary
        try:
            self.summary_text.config(state='normal')
            self.summary_text.delete('1.0', tk.END)
            self.summary_text.config(state='disabled')
        except Exception:
            pass

if __name__ == '__main__':
    root = tk.Tk()
    app = IanAirlinesApp(root)
    root.mainloop()