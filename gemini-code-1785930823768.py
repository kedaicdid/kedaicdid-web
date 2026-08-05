import zipfile

html_code = """<!doctype html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KedaiCdid - Pusat Joki & Jual Beli Akun</title>
    <style>
        /* CSS Reset & Variabel Warna Modern */
        :root {
            --bg-main: #f8fafc;
            --bg-card: #ffffff;
            --border-color: #e2e8f0;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --accent: #2563eb; 
            --accent-hover: #1d4ed8;
            --success: #10b981; 
            --warning: #fbbf24; 
            --danger: #ef4444;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Inter', -apple-system, sans-serif; scroll-behavior: smooth; }
        body { background-color: var(--bg-main); color: var(--text-main); line-height: 1.6; overflow-x: hidden; min-height: 100vh; display: flex; flex-direction: column; }
        
        /* Animasi Masuk */
        @keyframes fadeIn { from { opacity: 0; transform: translateY(15px); } to { opacity: 1; transform: translateY(0); } }
        .fade-in { animation: fadeIn 0.4s ease-out forwards; }

        @keyframes kelapKelip {
            0%, 100% { opacity: 1; border-color: var(--accent); color: var(--accent); box-shadow: 0 0 12px rgba(37,99,235,0.4); }
            50% { opacity: 0.3; border-color: var(--text-muted); color: var(--text-muted); box-shadow: none; }
        }

        @keyframes rgbGlow {
            0% { border-color: #ff0000; box-shadow: 0 0 15px rgba(255,0,0,0.3); }
            14% { border-color: #ff7f00; box-shadow: 0 0 15px rgba(255,127,0,0.3); }
            28% { border-color: #ffff00; box-shadow: 0 0 15px rgba(255,255,0,0.3); }
            42% { border-color: #00ff00; box-shadow: 0 0 15px rgba(0,255,0,0.3); }
            57% { border-color: #0000ff; box-shadow: 0 0 15px rgba(0,0,255,0.3); }
            71% { border-color: #4b0082; box-shadow: 0 0 15px rgba(75,0,130,0.3); }
            85% { border-color: #9400d3; box-shadow: 0 0 15px rgba(148,0,211,0.3); }
            100% { border-color: #ff0000; box-shadow: 0 0 15px rgba(255,0,0,0.3); }
        }

        .hero:hover, .box-card:hover, .method-card:hover, .price-card:hover, .game-card:hover,
        .btn-primary:hover, .btn-secondary:hover, .btn-nav-order:hover, .btn-cart:hover, .btn-load-more:hover {
            animation: rgbGlow 1.5s linear infinite !important;
            background: var(--bg-card) !important;
            color: var(--text-main) !important;
            transform: translateY(-4px);
        }

        /* Navbar */
        header {
            position: sticky; top: 0; z-index: 100;
            background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(10px);
            border-bottom: 1px solid var(--border-color);
            display: flex; justify-content: space-between; align-items: center;
            padding: 20px 8%; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.02);
        }
        .logo { font-size: 24px; font-weight: 900; color: var(--accent); text-decoration: none; letter-spacing: 0.5px; cursor: pointer; }
        nav { display: flex; gap: 35px; }
        nav a { color: var(--text-muted); text-decoration: none; font-size: 15px; font-weight: 600; cursor: pointer; transition: 0.3s; }
        nav a:hover, nav a.active { color: var(--accent); border-bottom: 2px solid var(--accent); padding-bottom: 2px; }
        .btn-nav-order { background: var(--accent); color: #ffffff; padding: 10px 22px; border-radius: 50px; font-weight: 600; font-size: 14px; text-decoration: none; transition: 0.3s; cursor: pointer; border: 2px solid var(--accent); }

        /* SPA Layout */
        .page-section { display: none; flex: 1; max-width: 1200px; margin: 0 auto; padding: 50px 5%; width: 100%; }
        .page-section.active { display: block; }

        /* General Card Style */
        .box-card, .method-card, .price-card, .game-card, .account-card {
            background: var(--bg-card);
            border: 2px solid var(--border-color);
            border-radius: 16px;
            box-shadow: 0 4px 6px -1px rgba(0,0,0,0.02);
            transition: 0.3s ease;
        }

        /* --- HALAMAN BERANDA --- */
        .hero { 
            text-align: center; padding: 70px 40px; margin-bottom: 40px; 
            background: transparent; color: var(--text-main);
            border: 2px solid var(--border-color); border-radius: 20px; 
            display: flex; flex-direction: column; justify-content: center; align-items: center;
            transition: 0.3s ease;
        }
        .live-badge-outline {
            display: inline-flex; align-items: center; gap: 8px; 
            font-size: 0.8rem; font-weight: 800; text-transform: uppercase; letter-spacing: 2px; 
            border: 2px solid var(--accent); color: var(--accent); 
            padding: 8px 20px; border-radius: 50px; background: transparent;
            animation: kelapKelip 1.5s infinite ease-in-out; margin-bottom: 25px;
        }
        .hero h1 { font-size: 3.5rem; font-weight: 900; margin-bottom: 15px; line-height: 1.2; }
        .hero p { color: var(--text-muted); font-size: 1.1rem; margin-bottom: 35px; max-width: 600px; }
        .hero-btns { display: flex; gap: 15px; justify-content: center; width: 100%; }
        .btn-primary { background: var(--accent); color: #ffffff; padding: 14px 32px; border-radius: 10px; font-weight: 700; text-decoration: none; display: inline-flex; align-items: center; justify-content: center; gap: 10px; transition: 0.3s; cursor: pointer; border: 2px solid var(--accent); border: none; }
        .btn-secondary { background: transparent; color: var(--text-main); padding: 14px 32px; border-radius: 10px; font-weight: 700; text-decoration: none; display: inline-flex; align-items: center; gap: 10px; transition: 0.3s; border: 2px solid var(--border-color); cursor: pointer; }

        .stats-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; text-align: center; margin-bottom: 40px; }
        .stat-card { padding: 25px; }
        .stat-card h3 { font-size: 2rem; font-weight: 900; margin-bottom: 5px; color: var(--accent); }
        .stat-card p { color: var(--text-muted); font-size: 0.85rem; font-weight: 600; text-transform: uppercase; }

        /* --- HALAMAN ORDER --- */
        .game-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-bottom: 40px; }
        .game-card { padding: 20px; display: flex; align-items: center; gap: 15px; cursor: pointer; }
        .game-card.active { border-color: var(--accent); background: #eff6ff; }
        .game-card.active .game-info h4 { color: var(--accent); }
        
        .game-icon { width: 65px; height: 65px; border-radius: 12px; background: #fff; display: flex; justify-content: center; align-items: center; border: 2px solid var(--border-color); overflow: hidden; padding: 0; font-size: 30px;}
        .game-icon img { width: 100%; height: 100%; object-fit: cover; }
        
        .game-info h4 { font-size: 1.05rem; font-weight: 800; }
        .game-info p { font-size: 0.85rem; color: var(--text-muted); font-weight: 500; }

        .catalog-container { display: none; } 
        .catalog-header { border-bottom: 2px solid var(--accent); padding-bottom: 10px; margin-bottom: 30px; }
        .catalog-header h3 { font-weight: 900; font-size: 1.4rem; color: var(--text-main); }
        
        .price-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 20px; }
        .price-card { padding: 25px; display: flex; flex-direction: column; justify-content: space-between; }
        .price-badge { font-size: 0.7rem; background: var(--success); color: #fff; padding: 4px 10px; border-radius: 6px; float: right; font-weight: 700; }
        .price-name { font-weight: 900; font-size: 1.2rem; margin-bottom: 5px; color: var(--text-main); }
        .price-game { font-size: 0.8rem; color: var(--text-muted); margin-bottom: 25px; font-weight: 600; text-transform: uppercase; }
        .price-val { font-size: 1.6rem; font-weight: 900; margin-bottom: 25px; display: flex; justify-content: space-between; align-items: center; color: var(--text-main); }
        
        .btn-cart { background: var(--accent); color: #ffffff; border: 2px solid var(--accent); padding: 14px; border-radius: 10px; text-align: center; text-decoration: none; font-size: 0.95rem; font-weight: 800; transition: 0.3s; display: block; box-shadow: 0 4px 10px rgba(37, 99, 235, 0.2); cursor: pointer; border: none;}

        /* --- CAROUSEL JUAL AKUN --- */
        .carousel-wrapper { position: relative; width: 100%; overflow: hidden; padding: 20px 0; }
        .carousel-track { display: flex; gap: 20px; overflow-x: auto; scroll-snap-type: x mandatory; scroll-behavior: smooth; padding: 10px; scrollbar-width: none; }
        .carousel-track::-webkit-scrollbar { display: none; }
        
        .account-card { min-width: 320px; max-width: 320px; flex-shrink: 0; scroll-snap-align: center; padding: 15px; display: flex; flex-direction: column; justify-content: space-between; position: relative; }
        .account-image-container { width: 100%; height: 320px; border-radius: 12px; overflow: hidden; margin-bottom: 15px; border: 2px solid var(--border-color); background: #000; }
        .account-image-container img { width: 100%; height: 100%; object-fit: cover; }
        
        .account-details { text-align: center; }
        .account-title { font-size: 1.1rem; font-weight: 900; margin-bottom: 5px; }
        .account-stats { font-size: 0.8rem; color: var(--text-muted); font-weight: 700; margin-bottom: 15px; background: #f1f5f9; padding: 8px; border-radius: 8px; }
        .account-price { font-size: 1.6rem; font-weight: 900; color: var(--accent); margin-bottom: 15px; }

        /* --- FITUR KERANJANG BARU (MEMANJANG, TENGAH, ANIMASI) --- */
        @keyframes slideToCenter {
            0% { left: 100%; transform: translate(50px, 0); opacity: 0; }
            100% { left: 50%; transform: translateX(-50%); opacity: 1; }
        }

        #floating-cart {
            position: fixed; 
            bottom: 25px; 
            left: 50%;
            transform: translateX(-50%); 
            background: var(--accent); 
            color: #fff;
            padding: 14px 32px; 
            border-radius: 50px; 
            display: flex; 
            justify-content: center; 
            align-items: center;
            gap: 10px; 
            font-size: 16px; 
            font-weight: 800;
            box-shadow: 0 10px 25px rgba(37, 99, 235, 0.5); 
            cursor: pointer; 
            z-index: 1000; 
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            animation: slideToCenter 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
            white-space: nowrap;
        }

        #floating-cart:hover { 
            transform: translateX(-50%) scale(1.05); 
            animation: rgbGlow 1.5s linear infinite; 
        }

        #cart-badge { 
            position: absolute; 
            top: -6px; 
            right: -6px; 
            background: var(--danger); 
            color: white; 
            font-size: 12px; 
            font-weight: bold; 
            width: 24px; 
            height: 24px; 
            border-radius: 50%; 
            display: flex; 
            justify-content: center; 
            align-items: center; 
            border: 2px solid #fff; 
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }

        #cart-modal {
            position: fixed; top: 0; right: -100%; width: 400px; max-width: 100%; height: 100vh;
            background: var(--bg-card); box-shadow: -10px 0 30px rgba(0,0,0,0.1); z-index: 2000;
            transition: 0.4s ease-in-out; display: flex; flex-direction: column; border-left: 2px solid var(--border-color);
        }
        #cart-modal.open { right: 0; }
        
        .cart-header { padding: 20px; border-bottom: 1px solid var(--border-color); display: flex; justify-content: space-between; align-items: center; background: var(--bg-main); }
        .cart-header h3 { font-weight: 900; font-size: 1.2rem; }
        .close-cart { background: transparent; border: none; font-size: 24px; cursor: pointer; color: var(--text-muted); }
        
        .cart-body { flex: 1; overflow-y: auto; padding: 20px; display: flex; flex-direction: column; gap: 15px; }
        .cart-item { display: flex; justify-content: space-between; align-items: center; padding: 15px; border: 1px solid var(--border-color); border-radius: 10px; }
        .cart-item-info h4 { font-size: 0.95rem; font-weight: 800; margin-bottom: 5px; }
        .cart-item-info p { font-size: 0.85rem; color: var(--accent); font-weight: 700; }
        .cart-item-controls { display: flex; align-items: center; gap: 10px; }
        .cart-btn-qty { background: var(--bg-main); border: 1px solid var(--border-color); width: 28px; height: 28px; border-radius: 6px; font-weight: bold; cursor: pointer; }
        .cart-item-qty { font-weight: 800; font-size: 0.9rem; width: 20px; text-align: center; }
        
        .cart-footer { padding: 20px; border-top: 1px solid var(--border-color); background: var(--bg-main); }
        .cart-total { display: flex; justify-content: space-between; font-size: 1.2rem; font-weight: 900; margin-bottom: 15px; }
        .btn-checkout { background: var(--success); color: white; width: 100%; padding: 15px; border: none; border-radius: 10px; font-size: 1.1rem; font-weight: 800; cursor: pointer; transition: 0.3s; box-shadow: 0 5px 15px rgba(16, 185, 129, 0.3); }
        .btn-checkout:hover { background: #059669; }

        #cart-overlay { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); z-index: 1500; display: none; opacity: 0; transition: 0.3s; }
        #cart-overlay.show { display: block; opacity: 1; }

        /* --- TESTIMONI & FORM INPUT --- */
        .btn-load-more { background: transparent; color: var(--accent); border: 2px solid var(--accent); padding: 14px 35px; border-radius: 10px; font-weight: 800; cursor: pointer; display: block; margin: 40px auto 0; transition: all 0.3s; font-size: 1rem; }
        .stars-container { color: var(--warning); font-size: 18px; letter-spacing: 2px; }
        
        .form-testi input, .form-testi select, .form-testi textarea { background: var(--bg-main); color: var(--text-main); font-family: inherit; font-size: 0.95rem; padding: 14px; border-radius: 10px; border: 2px solid var(--border-color); width: 100%; transition: 0.3s; outline: none; }
        .form-testi input:focus, .form-testi select:focus, .form-testi textarea:focus { border-color: var(--accent); }
        
        .rating-stars { display: flex; gap: 5px; font-size: 35px; cursor: pointer; }
        .rating-stars span { color: var(--border-color); transition: 0.2s; user-select: none; }
        .rating-stars span.active { color: var(--warning); text-shadow: 0 0 10px rgba(251, 191, 36, 0.5); }
        .time-ago { font-size: 0.8rem; color: var(--text-muted); font-weight: 500; }

        /* --- LIVE TOAST (Diperkecil) --- */
        #live-toast {
            position: fixed; bottom: 20px; left: 20px;
            background: #ffffff; border: 2px solid var(--border-color); border-left: 5px solid var(--success);
            padding: 10px 15px; border-radius: 10px; display: flex; align-items: center; gap: 12px; z-index: 1000; 
            width: 270px; opacity: 0; visibility: hidden; transform: translateY(15px); transition: 0.4s ease; 
            box-shadow: 0 10px 25px rgba(0,0,0,0.08);
        }
        #live-toast.show { opacity: 1; visibility: visible; transform: translateY(0); }
        .toast-icon { font-size: 16px; color: #fff; background: var(--success); width: 30px; height: 30px; display: flex; justify-content: center; align-items: center; border-radius: 50%; flex-shrink: 0; }
        .toast-title { font-size: 0.65rem; color: var(--success); font-weight: 800; text-transform: uppercase; margin-bottom: 2px; }
        .toast-desc { font-size: 0.8rem; color: var(--text-main); font-weight: 600; line-height: 1.3; }
        .toast-desc span { color: var(--accent); text-decoration: none; }

        footer { text-align: center; padding: 30px; border-top: 1px solid var(--border-color); color: var(--text-muted); font-size: 0.9rem; margin-top: auto; background: var(--bg-card); font-weight: 600; }

        @media (max-width: 768px) {
            .hero { padding: 40px 20px; }
            .hero h1 { font-size: 2.2rem; }
            .dashboard-layout { grid-template-columns: 1fr; }
            .stats-grid { grid-template-columns: repeat(2, 1fr); }
            .game-grid { grid-template-columns: 1fr; }
            header { padding: 15px; flex-direction: column; gap: 15px; }
            nav { gap: 15px; flex-wrap: wrap; justify-content: center; }
            #live-toast { bottom: 85px; left: 15px; width: calc(100% - 30px); max-width: 270px; }
        }
    </style>
</head>
<body>

    <!-- Header / Navbar -->
    <header>
        <a onclick="switchPage('beranda')" class="logo">KEDAICDID</a>
        <nav>
            <a onclick="switchPage('beranda')" id="nav-beranda" class="active">Beranda</a>
            <a onclick="switchPage('order')" id="nav-order">Order / Beli</a>
            <a onclick="switchPage('testimoni')" id="nav-testimoni">Testimoni</a>
            <a onclick="switchPage('faq')" id="nav-faq">FAQ</a>
        </nav>
        <a onclick="toggleCart()" class="btn-nav-order" style="background: var(--bg-main); color: var(--text-main); border-color: var(--border-color);">
            🛒 Keranjang
        </a>
    </header>

    <!-- FLOATING CART BUTTON (BARU & MEMANJANG) -->
    <div id="floating-cart" onclick="toggleCart()">
        🛒 Checkout Sekarang
        <div id="cart-badge">0</div>
    </div>

    <!-- CART MODAL & OVERLAY -->
    <div id="cart-overlay" onclick="toggleCart()"></div>
    <div id="cart-modal">
        <div class="cart-header">
            <h3>🛒 Keranjang Anda</h3>
            <button class="close-cart" onclick="toggleCart()">✖</button>
        </div>
        <div class="cart-body" id="cart-body-content">
            <!-- Isi Keranjang akan di-render di sini via JS -->
            <div style="text-align: center; color: var(--text-muted); margin-top: 50px;">Keranjang masih kosong.</div>
        </div>
        <div class="cart-footer">
            <div class="cart-total">
                <span>Total:</span>
                <span id="cart-total-price">Rp 0</span>
            </div>
            <button class="btn-checkout" onclick="checkoutWhatsApp()">Checkout via WhatsApp</button>
        </div>
    </div>

    <!-- HALAMAN BERANDA -->
    <main id="beranda" class="page-section active fade-in">
        <section class="hero">
            <div class="live-badge-outline">● BUKA 24 JAM</div>
            <h1>Pusat Joki & Jual Beli Akun<br>Terpercaya & Kilat</h1>
            <p>Spesialis Joki CDID & DDS aman 100% anti-minus. Serta menyediakan stok Akun Sultan Siap Pakai!</p>
            <div class="hero-btns">
                <a onclick="switchPage('order')" class="btn-primary">Lihat Katalog</a>
                <a href="https://wa.me/6289675650175" target="_blank" class="btn-secondary">Chat Admin WA</a>
            </div>
        </section>
        
        <section class="stats-grid">
            <div class="box-card stat-card"><h3>10K+</h3><p>Orders Done</p></div>
            <div class="box-card stat-card"><h3>24/7</h3><p>Support</p></div>
            <div class="box-card stat-card"><h3>< 1 Jam</h3><p>Proses Cepat</p></div>
            <div class="box-card stat-card"><h3>4.9/5</h3><p>Rating Pelanggan</p></div>
        </section>
    </main>

    <!-- HALAMAN ORDER -->
    <main id="order" class="page-section">
        <div style="margin-bottom: 40px; text-align: center;">
            <h2 style="font-weight: 900; font-size: 2.2rem; margin-bottom: 10px;">Pilih Kategori</h2>
            <p style="color: var(--text-muted); font-weight: 500;">Silakan pilih layanan Joki atau beli Akun Sultan di bawah ini.</p>
        </div>

        <div class="game-grid">
            <div class="box-card game-card active" id="btn-cdid" onclick="switchCatalog('cdid')">
                <div class="game-icon"><img src="noFilter.webp" alt="CDID"></div>
                <div class="game-info"><h4>Joki CDID</h4><p>6 Paket</p></div>
            </div>
            
            <div class="box-card game-card" id="btn-dds" onclick="switchCatalog('dds')">
                <div class="game-icon"><img src="noFilter (1).webp" alt="DDS"></div>
                <div class="game-info"><h4>Joki DDS</h4><p>5 Paket</p></div>
            </div>

            <div class="box-card game-card" id="btn-akun" onclick="switchCatalog('akun')">
                <div class="game-icon">💎</div>
                <div class="game-info"><h4>Beli Akun Sultan</h4><p>Stok Terbatas</p></div>
            </div>
        </div>

        <!-- KATALOG CDID (JOKI) -->
        <div id="catalog-cdid" class="catalog-container fade-in" style="display: block;">
            <div class="catalog-header"><h3>DAFTAR HARGA: Joki CDID</h3></div>
            <div class="price-grid">
                <div class="box-card price-card">
                    <div><span class="price-badge">TERSEDIA</span><div class="price-name">CDID 50M</div><div class="price-game">JOKI CAR DRIVING INDONESIA</div><div class="price-val">Rp 15.000</div></div>
                    <button class="btn-cart" onclick="addToCart('Joki CDID 50M', 15000, 'joki')">Tambah ke Keranjang</button>
                </div>
                <div class="box-card price-card">
                    <div><span class="price-badge">TERSEDIA</span><div class="price-name">CDID 100M</div><div class="price-game">JOKI CAR DRIVING INDONESIA</div><div class="price-val">Rp 25.000</div></div>
                    <button class="btn-cart" onclick="addToCart('Joki CDID 100M', 25000, 'joki')">Tambah ke Keranjang</button>
                </div>
                <div class="box-card price-card">
                    <div><span class="price-badge">TERSEDIA</span><div class="price-name">CDID 150M</div><div class="price-game">JOKI CAR DRIVING INDONESIA</div><div class="price-val">Rp 35.000</div></div>
                    <button class="btn-cart" onclick="addToCart('Joki CDID 150M', 35000, 'joki')">Tambah ke Keranjang</button>
                </div>
                <div class="box-card price-card">
                    <div><span class="price-badge">TERSEDIA</span><div class="price-name">CDID 200M</div><div class="price-game">JOKI CAR DRIVING INDONESIA</div><div class="price-val">Rp 50.000</div></div>
                    <button class="btn-cart" onclick="addToCart('Joki CDID 200M', 50000, 'joki')">Tambah ke Keranjang</button>
                </div>
                <div class="box-card price-card">
                    <div><span class="price-badge">TERSEDIA</span><div class="price-name">CDID 500M</div><div class="price-game">JOKI CAR DRIVING INDONESIA</div><div class="price-val">Rp 118.000</div></div>
                    <button class="btn-cart" onclick="addToCart('Joki CDID 500M', 118000, 'joki')">Tambah ke Keranjang</button>
                </div>
                <div class="box-card price-card">
                    <div><span class="price-badge">TERSEDIA</span><div class="price-name">CDID 1.000M</div><div class="price-game">JOKI CAR DRIVING INDONESIA</div><div class="price-val">Rp 250.000</div></div>
                    <button class="btn-cart" onclick="addToCart('Joki CDID 1.000M', 250000, 'joki')">Tambah ke Keranjang</button>
                </div>
            </div>
        </div>

        <!-- KATALOG DDS (JOKI) -->
        <div id="catalog-dds" class="catalog-container fade-in">
            <div class="catalog-header"><h3>DAFTAR HARGA: Joki DDS</h3></div>
            <div class="price-grid">
                <div class="box-card price-card">
                    <div><span class="price-badge" style="background: var(--accent);">JOKI</span><div class="price-name">500Jt Cash</div><div class="price-game">DRAG DRIVE SIMULATOR</div><div class="price-val">Rp 25.000</div></div>
                    <button class="btn-cart" onclick="addToCart('Joki DDS 500Jt Cash', 25000, 'joki')">Tambah ke Keranjang</button>
                </div>
                <div class="box-card price-card">
                    <div><span class="price-badge" style="background: var(--accent);">JOKI</span><div class="price-name">1M Cash</div><div class="price-game">DRAG DRIVE SIMULATOR</div><div class="price-val">Rp 50.000</div></div>
                    <button class="btn-cart" onclick="addToCart('Joki DDS 1M Cash', 50000, 'joki')">Tambah ke Keranjang</button>
                </div>
                <div class="box-card price-card">
                    <div><span class="price-badge" style="background: var(--accent);">JOKI</span><div class="price-name">2M Cash</div><div class="price-game">DRAG DRIVE SIMULATOR</div><div class="price-val">Rp 100.000</div></div>
                    <button class="btn-cart" onclick="addToCart('Joki DDS 2M Cash', 100000, 'joki')">Tambah ke Keranjang</button>
                </div>
                <div class="box-card price-card">
                    <div><span class="price-badge" style="background: var(--accent);">JOKI</span><div class="price-name">3M Cash</div><div class="price-game">DRAG DRIVE SIMULATOR</div><div class="price-val">Rp 150.000</div></div>
                    <button class="btn-cart" onclick="addToCart('Joki DDS 3M Cash', 150000, 'joki')">Tambah ke Keranjang</button>
                </div>
                <div class="box-card price-card">
                    <div><span class="price-badge" style="background: var(--accent);">JOKI</span><div class="price-name">4M Cash</div><div class="price-game">DRAG DRIVE SIMULATOR</div><div class="price-val">Rp 200.000</div></div>
                    <button class="btn-cart" onclick="addToCart('Joki DDS 4M Cash', 200000, 'joki')">Tambah ke Keranjang</button>
                </div>
            </div>
        </div>

        <!-- KATALOG AKUN -->
        <div id="catalog-akun" class="catalog-container fade-in">
            <div class="catalog-header">
                <h3>STOCK ADMIN: Akun Sultan Siap Pakai</h3>
                <p style="color: var(--danger); font-weight: 700; font-size: 0.9rem;">⚠️ Stok akun hanya 1 (Siapa Cepat Dia Dapat). Anti Hackback!</p>
            </div>
            
            <div class="carousel-wrapper">
                <div class="carousel-track" id="akun-carousel">
                    <!-- Akun 1 -->
                    <div class="account-card">
                        <div>
                            <div class="account-image-container"><img src="1784756168218.jpg" alt="Akun 1"></div>
                            <div class="account-details">
                                <div class="account-title">Akun Sultan #01 - Mclaren F1</div>
                                <div class="account-stats">CAR: 20 | GP: 2 | MONEY: 79M</div>
                                <div class="account-price">Rp 160.000</div>
                            </div>
                        </div>
                        <button class="btn-cart" onclick="addToCart('Akun Sultan #01 (Mclaren)', 160000, 'akun')" style="background: var(--warning); color: #000;">🛒 Beli Akun Ini</button>
                    </div>

                    <!-- Akun 2 -->
                    <div class="account-card">
                        <div>
                            <div class="account-image-container"><img src="IMG-20260722-WA0000.jpg" alt="Akun 2"></div>
                            <div class="account-details">
                                <div class="account-title">Akun Sultan #02 - SLS AMG</div>
                                <div class="account-stats">CAR: 72 | GP: 3 | MONEY: 84M</div>
                                <div class="account-price">Rp 188.000</div>
                            </div>
                        </div>
                        <button class="btn-cart" onclick="addToCart('Akun Sultan #02 (SLS AMG)', 188000, 'akun')" style="background: var(--warning); color: #000;">🛒 Beli Akun Ini</button>
                    </div>

                    <!-- Akun 3 -->
                    <div class="account-card">
                        <div>
                            <div class="account-image-container"><img src="IMG-20260721-WA0000.jpg" alt="Akun 3"></div>
                            <div class="account-details">
                                <div class="account-title">Akun Sultan #03 - Buffermacht</div>
                                <div class="account-stats">CAR: 50 | GP: X | MONEY: 221M</div>
                                <div class="account-price">Rp 165.000</div>
                            </div>
                        </div>
                        <button class="btn-cart" onclick="addToCart('Akun Sultan #03 (Buffermacht)', 165000, 'akun')" style="background: var(--warning); color: #000;">🛒 Beli Akun Ini</button>
                    </div>
                </div>
            </div>
        </div>
    </main>

    <!-- HALAMAN TESTIMONI & FAQ -->
    <main id="testimoni" class="page-section">
        <div style="text-align: center; margin-bottom: 40px;">
            <h2 style="font-weight: 900; font-size: 2.5rem; margin-bottom: 10px;">Testimoni Pelanggan</h2>
            <p style="color: var(--text-muted); font-weight: 500; font-size: 1.1rem;">Kumpulan bukti transaksi kepuasan pelanggan KEDAICDID.</p>
        </div>
        <div class="price-grid" id="testi-container"></div>
        <button class="btn-load-more" id="loadMoreBtn" onclick="window.loadMoreTesti()">Muat Lebih Banyak...</button>
    </main>

    <main id="faq" class="page-section">
        <div style="text-align: center; margin-bottom: 40px;">
            <h2 style="font-weight: 900; font-size: 2.2rem;">Pertanyaan Umum (FAQ)</h2>
        </div>
        <div class="box-card" style="padding: 50px; text-align: center;">
            <h3 style="margin-bottom: 15px; font-size: 1.5rem;">Punya pertanyaan?</h3>
            <p style="color: var(--text-muted); margin-bottom: 30px; font-weight: 500; font-size: 1.1rem;">Ada pertanyaan seputar prosedur keamanan atau sistem joki? Langsung tanyakan ke admin kami.</p>
            <a href="https://wa.me/6289675650175" target="_blank" class="btn-primary" style="display: inline-block;">Hubungi Admin via WhatsApp</a>
        </div>
    </main>

    <footer><p>© 2026 KEDAICDID. Seluruh transaksi terjamin aman & terpercaya.</p></footer>

    <!-- POPUP TRANSAKSI KIRI BAWAH -->
    <div id="live-toast">
        <div class="toast-icon" id="toast-icon">✓</div>
        <div>
            <div class="toast-title" id="toast-title">TRANSAKSI BARU</div>
            <div class="toast-desc" id="toast-text"><span>xX***Xx</span> baru saja order CDID 150M</div>
        </div>
    </div>

    <!-- SCRIPT UTAMA -->
    <script>
        // ==========================================
        // FUNGSI UMUM (Navigasi)
        // ==========================================
        window.switchPage = function(pageId) {
            document.querySelectorAll('.page-section').forEach(page => page.classList.remove('active'));
            document.querySelectorAll('nav a').forEach(link => link.classList.remove('active'));
            document.getElementById(pageId).classList.add('active');
            const activeNav = document.getElementById('nav-' + pageId);
            if(activeNav) activeNav.classList.add('active');
            window.scrollTo({ top: 0, behavior: 'smooth' });
        }

        window.switchCatalog = function(category) {
            document.getElementById('catalog-cdid').style.display = 'none';
            document.getElementById('catalog-dds').style.display = 'none';
            document.getElementById('catalog-akun').style.display = 'none';
            document.getElementById('btn-cdid').classList.remove('active');
            document.getElementById('btn-dds').classList.remove('active');
            document.getElementById('btn-akun').classList.remove('active');

            if(category === 'cdid') {
                document.getElementById('catalog-cdid').style.display = 'block';
                document.getElementById('btn-cdid').classList.add('active');
            } else if (category === 'dds') {
                document.getElementById('catalog-dds').style.display = 'block';
                document.getElementById('btn-dds').classList.add('active');
            } else if (category === 'akun') {
                document.getElementById('catalog-akun').style.display = 'block';
                document.getElementById('btn-akun').classList.add('active');
            }
        }

        // ==========================================
        // FITUR KERANJANG BELANJA (CART)
        // ==========================================
        let cartItems = [];

        function formatRupiah(angka) {
            return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', minimumFractionDigits: 0 }).format(angka);
        }

        window.addToCart = function(name, price, type) {
            const existingItem = cartItems.find(item => item.name === name);
            
            if (existingItem) {
                if (type === 'akun') {
                    alert("⚠️ Maaf, stok akun ini hanya 1! Tidak bisa ditambah lagi.");
                    return;
                }
                existingItem.qty += 1;
            } else {
                cartItems.push({ id: Date.now(), name, price, type, qty: 1 });
            }
            
            updateCartUI();
            
            // Animasi tombol keranjang tengah
            const cartBtn = document.getElementById('floating-cart');
            cartBtn.style.transform = 'translateX(-50%) scale(1.15)';
            setTimeout(() => cartBtn.style.transform = 'translateX(-50%) scale(1)', 200);
        }

        window.changeQty = function(id, delta, type) {
            const item = cartItems.find(i => i.id === id);
            if (item) {
                if (type === 'akun' && delta > 0) {
                    alert("⚠️ Maaf, stok akun ini hanya 1!");
                    return;
                }
                item.qty += delta;
                if (item.qty <= 0) {
                    cartItems = cartItems.filter(i => i.id !== id);
                }
                updateCartUI();
            }
        }

        window.updateCartUI = function() {
            const cartBody = document.getElementById('cart-body-content');
            const cartBadge = document.getElementById('cart-badge');
            const cartTotalEl = document.getElementById('cart-total-price');
            
            let totalItemCount = 0;
            let totalPrice = 0;
            cartBody.innerHTML = '';

            if (cartItems.length === 0) {
                cartBody.innerHTML = '<div style="text-align: center; color: var(--text-muted); margin-top: 50px;">Keranjang masih kosong.</div>';
                cartBadge.innerText = '0';
                cartTotalEl.innerText = 'Rp 0';
                return;
            }

            cartItems.forEach(item => {
                totalItemCount += item.qty;
                totalPrice += (item.price * item.qty);
                
                cartBody.innerHTML += `
                    <div class="cart-item">
                        <div class="cart-item-info">
                            <h4>${item.name}</h4>
                            <p>${formatRupiah(item.price)}</p>
                        </div>
                        <div class="cart-item-controls">
                            <button class="cart-btn-qty" onclick="changeQty(${item.id}, -1, '${item.type}')">-</button>
                            <span class="cart-item-qty">${item.qty}</span>
                            <button class="cart-btn-qty" onclick="changeQty(${item.id}, 1, '${item.type}')" ${item.type === 'akun' ? 'disabled style="opacity:0.5"' : ''}>+</button>
                        </div>
                    </div>
                `;
            });

            cartBadge.innerText = totalItemCount;
            cartTotalEl.innerText = formatRupiah(totalPrice);
        }

        window.toggleCart = function() {
            const modal = document.getElementById('cart-modal');
            const overlay = document.getElementById('cart-overlay');
            modal.classList.toggle('open');
            overlay.classList.toggle('show');
        }

        window.checkoutWhatsApp = function() {
            if (cartItems.length === 0) {
                alert("Keranjang Anda kosong!");
                return;
            }

            let message = "Halo Admin KEDAICDID, saya mau order:\\n\\n";
            let totalPrice = 0;

            cartItems.forEach(item => {
                let subTotal = item.price * item.qty;
                totalPrice += subTotal;
                message += `- ${item.qty}x ${item.name} (${formatRupiah(subTotal)})\\n`;
            });

            message += `\\n*Total Tagihan: ${formatRupiah(totalPrice)}*`;
            message += "\\n\\nMohon info pembayaran via apa min?";

            const encodedMessage = encodeURIComponent(message);
            window.open(`https://wa.me/6289675650175?text=${encodedMessage}`, '_blank');
            toggleCart();
        }

        // ==========================================
        // AUTO SCROLL CAROUSEL AKUN
        // ==========================================
        const track = document.getElementById('akun-carousel');
        let scrollAmount = 0;
        
        setInterval(() => {
            if(document.getElementById('catalog-akun').style.display === 'block') {
                let maxScroll = track.scrollWidth - track.clientWidth;
                scrollAmount += 340;
                if (scrollAmount > maxScroll) {
                    scrollAmount = 0;
                }
                track.scrollTo({ left: scrollAmount, behavior: 'smooth' });
            }
        }, 3500);

        // ==========================================
        // MOCKUP TESTIMONI & TOAST
        // ==========================================
        function timeAgo(time) {
            const diff = Math.floor((Date.now() - time) / 1000);
            if (diff < 60) return "Beberapa detik lalu";
            const minutes = Math.floor(diff / 60);
            if (minutes < 60) return minutes + " menit lalu";
            const hours = Math.floor(minutes / 60);
            if (hours < 24) return hours + " jam lalu";
            return Math.floor(hours / 24) + " hari lalu";
        }

        let testiDitampilkan = 0;
        const wadahTesti = document.getElementById('testi-container');
        const mockupData = [
            {nama: "Ka***n", komen: "Mantap bang prosesnya instan, adminnya ramah", layanan: "Joki CDID 500M", rating: 5, time: Date.now() - 3600000},
            {nama: "Be***l", komen: "Gila cepet abis, harga pelajar hasil sultan", layanan: "Joki DDS 1M", rating: 5, time: Date.now() - 7200000},
            {nama: "Xx***er", komen: "Fix langganan, aman 100%", layanan: "Akun Sultan #01", rating: 5, time: Date.now() - 10000000}
        ];

        window.loadMoreTesti = function() {
            let htmlKumpulan = "";
            mockupData.forEach(data => {
                htmlKumpulan += `
                    <div class="box-card fade-in" style="padding: 25px;">
                        <div style="display: flex; justify-content: space-between; margin-bottom: 15px;">
                            <div class="stars-container">★★★★★</div>
                            <div class="time-ago">${timeAgo(data.time)}</div>
                        </div>
                        <p style="font-style: italic; font-size: 0.95rem; color: var(--text-muted); margin-bottom: 25px;">"${data.komen}"</p>
                        <div style="font-weight: 900; font-size: 1.1rem; margin-bottom: 5px;">${data.nama}</div>
                        <div style="font-size: 0.85rem; color: var(--success); font-weight: 700;">✓ Membeli ${data.layanan}</div>
                    </div>
                `;
            });
            wadahTesti.insertAdjacentHTML('beforeend', htmlKumpulan);
            document.getElementById('loadMoreBtn').style.display = 'none';
        }

        function showRandomToast() {
            const toast = document.getElementById('live-toast');
            if(!toast.classList.contains('show')) {
                toast.classList.add('show');
                setTimeout(() => toast.classList.remove('show'), 4000);
            }
            setTimeout(showRandomToast, Math.floor(Math.random() * (12000 - 6000 + 1) + 6000));
        }
        setTimeout(showRandomToast, 2000);
        window.loadMoreTesti();

    </script>
</body>
</html>"""

readme_code = """# KedaiCdid - Web Joki & Store

Repository ini berisi kode sumber untuk website **KedaiCdid**, pusat layanan Joki CDID & DDS serta jual beli akun game siap pakai.

## 🚀 Panduan Upload & Hosting Gratis di GitHub Pages

Berikut adalah langkah-langkah paling mudah untuk mengonline-kan website ini secara gratis menggunakan GitHub Pages:

### Langkah 1: Buat Repository di GitHub
1. Pastikan Anda sudah login ke [GitHub](https://github.com/).
2. Klik tombol **"+"** di pojok kanan atas, lalu pilih **New repository**.
3. Di kolom **Repository name**, masukkan nama website Anda (misalnya: `kedaicdid-web`).
4. Pastikan opsi **Public** terpilih agar website bisa diakses orang lain.
5. Jangan centang "Add a README file" dulu (kita sudah punya file README ini).
6. Klik tombol **Create repository**.

### Langkah 2: Upload File
1. Di halaman selanjutnya (di bagian *Quick setup*), cari teks biru bertuliskan **uploading an existing file** lalu klik.
2. Ekstrak (Unzip) file `.zip` yang baru saja Anda download dari saya.
3. *Drag & Drop* (seret) file `index.html` dan `README.md` (dan juga gambar-gambar produk Anda jika ada di folder yang sama) ke dalam kotak upload di layar GitHub.
4. Tunggu proses upload selesai.
5. Scroll ke bawah, klik tombol hijau **Commit changes**.

### Langkah 3: Meng-Online-kan Website (GitHub Pages)
1. Setelah file berhasil di-upload, klik tab ⚙️ **Settings** di menu atas repository Anda.
2. Di menu sebelah kiri, scroll ke bawah dan klik **Pages**.
3. Di bagian **Build and deployment**, cari tulisan **Branch**.
4. Ubah kotak dropdown yang bertuliskan `None` menjadi `main` (atau `master`).
5. Klik **Save**.
6. Selesai! Tunggu sekitar 1-3 menit. Refresh halaman *Pages* tersebut, dan GitHub akan memunculkan link live website Anda di bagian atas (contoh: `https://username.github.io/kedaicdid-web/`).

Selamat, website KEDAICDID Anda sudah resmi Online dan siap menerima order! 🎉
"""

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_code)

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme_code)

zip_filename = "KedaiCdid_GitHub_Ready.zip"
with zipfile.ZipFile(zip_filename, 'w') as zf:
    zf.write('index.html')
    zf.write('README.md')

print(f"Zip created successfully: {zip_filename}")