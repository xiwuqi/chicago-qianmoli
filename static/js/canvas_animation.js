// static/js/canvas_animation.js

const canvas = document.getElementById('hero-canvas');
const ctx = canvas.getContext('2d');
let particles = [];
let width, height;

// 设置线条(粒子)的属性
const particleSettings = {
    count: 100, // 屏幕上线条的数量
    maxSpeed: 0.3, // 移动速度
    minSpeed: 0.1,
    color: 'rgba(255, 255, 255, 0.2)', // 线条颜色
    connectionDistance: 120 // 线条开始连接的距离
};


// 初始化画布和粒子
function init() {
    width = canvas.parentElement.offsetWidth;
    height = canvas.parentElement.offsetHeight;
    canvas.width = width;
    canvas.height = height;

    particles = [];
    for (let i = 0; i < particleSettings.count; i++) {
        particles.push(createParticle());
    }
}

// 创建单个粒子（即线条的端点）
function createParticle() {
    const x = Math.random() * width;
    const y = Math.random() * height;
    const speed = Math.random() * (particleSettings.maxSpeed - particleSettings.minSpeed) + particleSettings.minSpeed;
    const angle = Math.random() * 2 * Math.PI;

    return {
        x: x,
        y: y,
        vx: Math.cos(angle) * speed,
        vy: Math.sin(angle) * speed
    };
}

// 动画循环
function animate() {
    // 清除上一帧的画面
    ctx.clearRect(0, 0, width, height);

    // 更新并绘制每个粒子的位置
    particles.forEach(p => {
        p.x += p.vx;
        p.y += p.vy;

        // 边界检测，让粒子循环出现
        if (p.x < 0) p.x = width;
        if (p.x > width) p.x = 0;
        if (p.y < 0) p.y = height;
        if (p.y > height) p.y = 0;
    });

    // 绘制粒子之间的连接线
    ctx.strokeStyle = particleSettings.color;
    ctx.lineWidth = 1;
    for (let i = 0; i < particles.length; i++) {
        for (let j = i + 1; j < particles.length; j++) {
            const dx = particles[i].x - particles[j].x;
            const dy = particles[i].y - particles[j].y;
            const distance = Math.sqrt(dx * dx + dy * dy);

            if (distance < particleSettings.connectionDistance) {
                ctx.beginPath();
                ctx.moveTo(particles[i].x, particles[i].y);
                ctx.lineTo(particles[j].x, particles[j].y);
                // 让线条的透明度随距离变化
                ctx.globalAlpha = 1 - (distance / particleSettings.connectionDistance);
                ctx.stroke();
            }
        }
    }
    ctx.globalAlpha = 1; // 重置透明度

    // 请求下一帧动画
    requestAnimationFrame(animate);
}

// 监听窗口大小变化，重新初始化
window.addEventListener('resize', init);

// 启动！
init();
animate();