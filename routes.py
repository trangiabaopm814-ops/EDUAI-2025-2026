from flask import render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from models import User, HocBa, BaiTap
from database import db

def init_routes(app):
    @app.route('/')
    def index():
        return redirect(url_for('login'))

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            sdt_gmail = request.form['sdt_gmail']
            mat_khau = request.form['mat_khau']
            user = User.query.filter_by(sdt_gmail=sdt_gmail).first()
            if user and check_password_hash(user.mat_khau, mat_khau):
                session['user_id'] = user.id
                session['vai_tro'] = user.vai_tro
                return redirect(url_for(f'dashboard_{user.vai_tro}'))
            flash('Sai thông tin đăng nhập')
        return render_template('login.html')

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            vai_tro = request.form['vai_tro']
            ho_ten = request.form['ho_ten']
            sdt_gmail = request.form['sdt_gmail']
            mat_khau = generate_password_hash(request.form['mat_khau'])
            tinh_thanh = request.form['tinh_thanh']
            # Thêm fields tùy vai trò
            user = User(ho_ten=ho_ten, sdt_gmail=sdt_gmail, mat_khau=mat_khau, vai_tro=vai_tro, tinh_thanh=tinh_thanh)
            if vai_tro == 'giao_vien':
                user.lop = request.form['lop_chu_nhiem']
                user.truong = request.form['truong_cong_tac']
            elif vai_tro == 'hoc_sinh':
                user.lop = request.form['lop']
                user.truong = request.form['truong_hoc']
            # Tương tự cho hieu_truong và admin
            db.session.add(user)
            db.session.commit()
            flash('Đăng ký thành công')
            return redirect(url_for('login'))
        return render_template('register.html')

    # Dashboard giáo viên (giao_vien)
    @app.route('/dashboard_giao_vien')
    def dashboard_giao_vien():
        if 'vai_tro' not in session or session['vai_tro'] != 'giao_vien':
            return redirect(url_for('login'))
        return render_template('dashboard_gv.html')

    # Tương tự cho các dashboard khác: hoc_sinh, hieu_truong, admin

    @app.route('/quan_ly_hoc_ba', methods=['GET', 'POST'])
    def quan_ly_hoc_ba():
        # Logic thêm học sinh, nhập điểm, lời phê (sử dụng form)
        pass  # Implement chi tiết

    @app.route('/giao_bai_tap', methods=['GET', 'POST'])
    def giao_bai_tap():
        # Logic chọn lớp, AI gợi ý (placeholder: call API Cốc Cốc nếu có)
        pass  # Implement chi tiết

    # Mini games: Sử dụng JS ở frontend
    @app.route('/mini_games')
    def mini_games():
        return render_template('mini_games.html')

    # Cài đặt
    @app.route('/cai_dat', methods=['GET', 'POST'])
    def cai_dat():
        # Cập nhật thông tin, mật khẩu, giao diện (lưu session hoặc DB)
        pass

    # Quên mật khẩu: Gửi email (cần thêm library như flask-mail)
    # AI hỗ trợ: Placeholder, sử dụng requests đến API bên ngoài