// Fade-in on load
window.onload = function() {
    document.body.style.opacity = 1;
};

// Mini game example: Xoay vòng may mắn (random học sinh)
function randomHocSinh(danhSach) {
    const randomIndex = Math.floor(Math.random() * danhSach.length);
    alert('Học sinh trúng: ' + danhSach[randomIndex]);
    // Thêm hiệu ứng rung: document.body.classList.add('shake');
}

// Bom nổ: Countdown
function startBom(gio, phut, giay) {
    let time = gio*3600 + phut*60 + giay;
    const interval = setInterval(() => {
        time--;
        if (time <= 0) {
            clearInterval(interval);
            alert('BOOM!');
            // Hiệu ứng rung màn hình
            document.body.style.animation = 'shake 0.5s';
        }
    }, 1000);
}

// Quản lý tiếng ồn: Yêu cầu micro (Web Audio API)
navigator.mediaDevices.getUserMedia({ audio: true }).then(stream => {
    // Đo decibel (cần thư viện thêm)
});