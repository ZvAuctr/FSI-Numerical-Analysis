# 第四阶段复算说明

从解压后的 phase4 目录工作。记录环境为 CPython 3.12.14、SymPy 1.14.0、mpmath 1.3.0。P2 两个程序只用 Python 标准库。所有程序均离线，无需前期目录、工程数据或商业求解器。请保留 Python 断言，勿用优化模式。以下命令只向屏幕写结果。

    python -B experiments/p3_convergence.py
    python -B experiments/p3_energy.py
    python -B experiments/p3_audit.py
    python -B experiments/p2_phase4.py
    python -B experiments/p2_triangles.py

|程序|预期记录|范围|
|---|---|---|
|[p3_convergence.py](p3_convergence.py)|[p3_results.txt](p3_results.txt)|70 位数值计算。以四个基状态逐次解流体及结构子步，通过四阶矩阵快速幂到最后一个网格时刻。大截断数只是频率参数。每次只算一个模态。|
|[p3_energy.py](p3_energy.py)|[energy_results.txt](energy_results.txt)|在多项式环中解两组十元对称 Stein 方程并反代，检查两个边界限制式和整除性。|
|[p3_audit.py](p3_audit.py)|[audit_results.txt](audit_results.txt)|从三个物理子步方程消元，核对四次式、Cayley 变换、临界 Jordan 系数、比较状态的缺陷方向与已导出能量表。未调用前一个脚本。|
|[p2_phase4.py](p2_phase4.py)|[p2_results.txt](p2_results.txt)|有理数连续区域覆盖、相位等号点插值、96 组增广矩阵行空间比较。断言失败即不能采用对应证书。|
|[p2_triangles.py](p2_triangles.py)|[triangles_results.txt](triangles_results.txt)|用半平面裁剪直接求面积并以每个方向的万分之一位移判断单侧梯度。所选有理样例中非接触点到各整格线的坐标差远大于扰动。单独构造的模板最后才与边公式比较。|

[能量系数](energy_coefficients.json) 为原始坐标 $(x,v,u,w)$ 中矩阵 $P$ 的上三角。键从 0 编号，每项顺序为 $r,g,d$ 的指数和整数系数。非对角项在二次型中出现两次。$P$ 已包含标量 $K_0$。如需重新导出，可运行下列命令并与存档逐字节比较，输出路径请选新文件。

    python -B experiments/p3_energy.py --export local-energy-check.json

P3 的数值日志未给出舍入误差严格包围。P2 的根表虽以十进制格点取整，接受标准使用有理余量。前者用来检查推导，后者属于证明的有限算术步骤。
