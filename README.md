# Calculator Bug Test Project

一个带有多个bug的Python计算器项目，用于测试AI Agent自动修复bug的完整流程。

## 已知Bug列表

1. **divide函数** - 没有处理除零异常
2. **power函数** - 0次幂返回0而非1
3. **factorial函数** - 没有处理负数输入和0的阶乘
4. **is_prime函数** - 2被判定为非质数，1被判定为质数，4被判定为质数
5. **fibonacci函数** - 没有处理n=0和n=1的边界情况

## 运行测试

```bash
pip install pytest
pytest test_calculator.py -v
```

预期：多个测试失败，需要修复calculator.py中的bug。
