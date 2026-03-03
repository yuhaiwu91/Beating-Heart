#Bella 爱心方程生成心跳动画

import random
from math import sin, cos, pi, log
from tkinter import *
 
# --- 常量定义 ---
CANVAS_WIDTH = 840      # 画布的宽
CANVAS_HEIGHT = 680     # 画布的高
CANVAS_CENTER_X = CANVAS_WIDTH / 2  # 画布中心的X轴坐标
CANVAS_CENTER_Y = CANVAS_HEIGHT / 2  # 画布中心的Y轴坐标
IMAGE_ENLARGE = 11      # 放大比例
HEART_COLOR = "#EEAEEE" # 爱心颜色
 
def heart_function(t):
    """
    爱心函数生成器（参数方程）。
    移除了冗余的 shrink_ratio 参数。
    :param t: 参数 (0 到 2*pi)
    :return: 坐标
    """
    # 基础函数 (已合并 -2*cos(3*t) - cos(3*t) 为 -3*cos(3*t))
    x = 17 * (sin(t) ** 3)
    y = -(16 * cos(t) - 5 * cos(2 * t) - 3 * cos(3 * t)) 
 
    # 放大并移到画布中央
    x *= IMAGE_ENLARGE
    y *= IMAGE_ENLARGE
    x += CANVAS_CENTER_X
    y += CANVAS_CENTER_Y
 
    return int(x), int(y)
 
 
def scatter_inside(x, y, beta=0.15):
    """
    随机内部扩散
    """
    ratio_x = - beta * log(random.random())
    ratio_y = - beta * log(random.random())
 
    dx = ratio_x * (x - CANVAS_CENTER_X)
    dy = ratio_y * (y - CANVAS_CENTER_Y)
 
    return x - dx, y - dy
 
 
def shrink(x, y, ratio):
    """
    抖动/收缩，主要用于光环
    """
    force = -1 / (((x - CANVAS_CENTER_X) ** 2 + (y - CANVAS_CENTER_Y) ** 2) ** 0.6) 
    dx = ratio * force * (x - CANVAS_CENTER_X)
    dy = ratio * force * (y - CANVAS_CENTER_Y)
    return x - dx, y - dy
 
 
def curve(p):
    """
    自定义曲线函数，调整跳动周期
    """
    return 2 * (2 * sin(4 * p)) / (2 * pi)
 
 
class Heart:
    """
    爱心类，预计算所有帧的粒子坐标。
    """
 
    def __init__(self, generate_frame=20):
        self._points = set()
        self._edge_diffusion_points = set()
        self._center_diffusion_points = set()
        self.all_points = {}
        
        # 优化：减少初始轮廓点数，提高性能
        self.build(1000) 
 
        self.generate_frame = generate_frame
        for frame in range(generate_frame):
            self.calc(frame)
 
    def build(self, number):
        # 爱心轮廓
        for _ in range(number):
            t = random.uniform(0, 2 * pi)
            x, y = heart_function(t)
            self._points.add((x, y))
 
        # 爱心内边缘扩散
        for _x, _y in list(self._points):
            for _ in range(3):
                x, y = scatter_inside(_x, _y, 0.05)
                self._edge_diffusion_points.add((x, y))
 
        # 爱心内中心扩散
        point_list = list(self._points)
        # 优化：减少中心扩散点数 (原 10000 -> 5000)
        for _ in range(5000): 
            x, y = random.choice(point_list)
            x, y = scatter_inside(x, y, 0.27)
            self._center_diffusion_points.add((x, y))
 
    @staticmethod
    def calc_position(x, y, ratio):
        """计算当前帧点的动态位置"""
        # 调整缩放比例
        force = 1 / (((x - CANVAS_CENTER_X) ** 2 + (y - CANVAS_CENTER_Y) ** 2) ** 0.420)
 
        dx = ratio * force * (x - CANVAS_CENTER_X) + random.randint(-1, 1)
        dy = ratio * force * (y - CANVAS_CENTER_Y) + random.randint(-1, 1)
 
        return x - dx, y - dy
 
    def calc(self, generate_frame):
        ratio = 15 * curve(generate_frame / 10 * pi)
 
        halo_radius = int(4 + 6 * (1 + curve(generate_frame / 10 * pi)))
        # 优化：减少光环最大点数 (原 3000+4000 -> 1500+2000)
        halo_number = int(1500 + 2000 * abs(curve(generate_frame / 10 * pi) ** 2))
 
        all_points = []
 
        # 光环
        heart_halo_point = set()
        for _ in range(halo_number):
            t = random.uniform(0, 2 * pi)
            # heart_function 在此不需要 shrink_ratio 参数
            x, y = heart_function(t) 
            x, y = shrink(x, y, halo_radius)
            
            if (x, y) not in heart_halo_point:
                heart_halo_point.add((x, y))
                
                # 添加随机偏移，形成光晕效果
                x += random.randint(-60, 60)
                y += random.randint(-60, 60)
                size = random.choice((1, 1, 2))
                
                # 优化：移除原代码中重复的 (+-20) 硬编码偏移点
                all_points.append((x, y, size)) 
 
        # 轮廓
        for x, y in self._points:
            x, y = self.calc_position(x, y, ratio)
            size = random.randint(1, 3)
            all_points.append((x, y, size))
 
        # 边缘扩散
        for x, y in self._edge_diffusion_points:
            x, y = self.calc_position(x, y, ratio)
            size = random.randint(1, 2)
            all_points.append((x, y, size))
 
        # 中心扩散
        for x, y in self._center_diffusion_points:
            x, y = self.calc_position(x, y, ratio)
            size = random.randint(1, 2)
            all_points.append((x, y, size))
 
        self.all_points[generate_frame] = all_points
 
    def render(self, render_canvas, render_frame):
        for x, y, size in self.all_points[render_frame % self.generate_frame]:
            render_canvas.create_rectangle(x, y, x + size, y + size, width=0, fill=HEART_COLOR)
 
 
def draw(main: Tk, render_canvas: Canvas, render_heart: Heart, render_frame=0):
    render_canvas.delete('all')
    render_heart.render(render_canvas, render_frame)
    
    # 性能优化点：将 1 改为 10 或 20 可降低帧率和 CPU 占用
    main.after(1, draw, main, render_canvas, render_heart, render_frame + 1)
 
 
def on_closing(root):
    """窗口关闭处理函数，用于优雅地退出程序"""
    root.destroy()
 
 
if __name__ == '__main__':
    root = Tk()
    root.title("跳动的爱心")
    
    # 优化：添加窗口关闭协议，解决 VS Code 等环境中窗口难以关闭的问题
    root.protocol("WM_DELETE_WINDOW", lambda: on_closing(root))
    
    canvas = Canvas(root, bg='black', height=CANVAS_HEIGHT, width=CANVAS_WIDTH)
    canvas.pack()
    heart = Heart()
    draw(root, canvas, heart)
    root.mainloop()