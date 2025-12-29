from database import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ho_ten = db.Column(db.String(100), nullable=False)
    sdt_gmail = db.Column(db.String(100), unique=True, nullable=False)
    mat_khau = db.Column(db.String(100), nullable=False)
    vai_tro = db.Column(db.String(20), nullable=False)  # 'giao_vien', 'hoc_sinh', 'hieu_truong', 'admin'
    lop = db.Column(db.String(50))  # Cho GV/HS
    truong = db.Column(db.String(100))
    tinh_thanh = db.Column(db.String(50))

class HocBa(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    mon_hoc = db.Column(db.String(50))
    diem_thuong_xuyen = db.Column(db.Float)
    giua_ki_1 = db.Column(db.Float)
    cuoi_ki_1 = db.Column(db.Float)
    giua_ki_2 = db.Column(db.Float)
    cuoi_ki_2 = db.Column(db.Float)
    loi_phe = db.Column(db.Text)

class BaiTap(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    gv_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    hs_id = db.Column(db.Integer, db.ForeignKey('user.id'))  # Null nếu giao cả lớp
    mon = db.Column(db.String(50))
    ten_sach = db.Column(db.String(100))
    bai = db.Column(db.String(50))
    noi_dung = db.Column(db.Text)  # AI gợi ý