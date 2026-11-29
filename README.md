# pairwise-taiping-drum-onset

## 领域

游戏、图形与多媒体

## 主题

太平鼓齐击的瞬态定位与多轨漂移

## 说明

鼓点按高频包络拐点定位、多轨按互相关漂移曲线重采样、机位按共用时基对齐。

初始状态下 `av/taipingdrum.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
