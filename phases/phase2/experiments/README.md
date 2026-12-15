# 小规模交叉检验

从解压后的 phase2 目录运行，复现已归档的标准输出。所用环境为 Python 3.12.14、NumPy 2.3.5、SymPy 1.14.0。两份程序均不访问网络，输入直接写在源码中。

```sh
python experiments/p3_verify.py
OPENBLAS_NUM_THREADS=1 python experiments/p2_verify.py
```

|程序|两条独立路径|对应日志|
|---|---|---|
|[p3_verify.py](p3_verify.py)|用两个原始子步作用于基向量，再对矩阵求符号特征多项式；另以有理系数在原单位圆上做 Schur 递推，与 Cayley–Hurwitz 三个不等式比较。固定 360 组参数，另测三种边界和有限模态反例。|[p3_results.txt](p3_results.txt)|
|[p2_verify.py](p2_verify.py)|直接求三角形梯度、裁剪相交多边形、定位重心，装配三个矩阵并作 SVD。另一实现用平行四边形的取整公式计算每个频率的乘子。共 11 组，最大网格 6×6。|[p2_results.txt](p2_results.txt)|

P3 的 Schur 程序按降幂系数工作。若最高次系数和常数项分别为 $l,d$，严格圆内要求 $|d|<|l|$；在此前提下按经典 Schur 递推转为 $(lF(z)-d z^nF(1/z))/z$ 并降阶。严格不等号保留临界时刻和临界时刻两侧的一位区别。P3 没有以浮点求根作边界判据。

P2 用双精度浮点，断言阈值为 $10^{-11}$。末列是精确积分、求积与刚度三种矩阵在各 Fourier 特征向量上的最大绝对残差。每个程序成功退出表示所有内置断言通过；不同 BLAS 的末位残差可能不同。日志中的数字只证实这些实际运行的实例。
