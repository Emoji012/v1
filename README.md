# Flask CSV 数据处理工具

这是一个使用 Flask 和 pandas 编写的 CSV 数据处理 Web 小项目。

用户可以在网页中上传 CSV 文件，预览数据，选择某一列进行处理，下载处理后的 CSV，也可以继续基于处理结果进行下一步处理。

## 功能

- 上传 CSV 文件
- 校验文件类型是否为 CSV
- 检查空 CSV 或无法读取的 CSV
- 预览 CSV 的前 10 行数据
- 显示数据总行数和总列数
- 选择一列进行处理
- 支持文本处理：
  - 去除首尾空格
  - 转为大写
  - 转为小写
- 支持空值处理：
  - 填充空值
- 支持数值处理：
  - 加上指定数字
  - 乘以指定数字
- 保存处理后的 CSV 到 `processed/`
- 下载处理结果
- 继续处理当前结果
- 撤销本次操作，回退到处理前的数据
- 基础错误提示

## 项目结构

```text
v1/
├── app.py                  # Flask 主程序
├── requirements.txt        # 项目依赖
├── sample_data.csv         # 示例 CSV 数据
├── static/
│   └── style.css           # 页面样式
├── templates/
│   ├── base.html           # 公共页面结构
│   ├── index.html          # 上传页面
│   ├── preview.html        # 数据预览和处理表单页面
│   └── result.html         # 处理结果页面
├── uploads/                # 保存上传的原始 CSV
└── processed/              # 保存处理后的 CSV
```

## 运行环境

项目主要依赖：

- Python 3
- Flask
- pandas

## 安装依赖

进入项目目录：

```bash
cd "/Users/hezhengchen/project/Flask Web/v1"
```

创建虚拟环境：

```bash
python3 -m venv .venv
```

激活虚拟环境：

```bash
source .venv/bin/activate
```

安装依赖：

```bash
pip install -r requirements.txt
```

## 启动项目

确保已经进入 `v1` 目录，并且虚拟环境已激活：

```bash
python app.py
```

启动成功后，在浏览器中打开：

```text
http://127.0.0.1:5000
```

## 使用方法

1. 打开首页。
2. 上传一个 CSV 文件。
3. 查看数据预览。
4. 选择要处理的列。
5. 选择处理方式。
6. 根据需要填写附加参数。
7. 点击“执行所选”。
8. 在结果页查看处理后的数据。
9. 可以下载处理结果，也可以继续处理当前数据。
10. 如果对本次处理不满意，可以点击撤销本次操作。

## 示例数据

项目提供了一个示例文件：

```text
sample_data.csv
```

它包含 4 列、20 行数据：

- `name`
- `score`
- `city`
- `department`

可以用它测试：

- `name` 列去除首尾空格
- `score` 列填充空值
- `score` 列加上指定数字
- `score` 列乘以指定数字
- 文本列转为大写或小写

## 附加参数说明

不同处理方式对“附加参数”的要求不同：

- 去除首尾空格：不用填写
- 转为大写：不用填写
- 转为小写：不用填写
- 填充空值：填写要填入的内容
- 加上指定数字：填写要加的数字
- 乘以指定数字：填写倍数

例如：

```text
选择 score 列
选择“加上指定数值”
附加参数输入 10
```

处理后，`score` 列中的数字会全部加 10。

## 主要路由

```text
/                   上传 CSV 页面
/preview            数据预览页面
/process            处理数据
/download/<filename> 下载处理结果
/undo               撤销本次操作
```

## 运行产物

项目运行时会生成：

- `uploads/`：用户上传的 CSV
- `processed/`：处理后的 CSV

这些文件属于运行产物，不属于核心源代码。

## 常见问题

### 1. 为什么不能用 VS Code Live Server 打开？

这个项目是 Flask 项目，需要通过 Python 启动服务器。

不要用 Live Server 打开 HTML 文件。应该运行：

```bash
python app.py
```

然后访问：

```text
http://127.0.0.1:5000
```

### 2. 为什么要使用虚拟环境？

虚拟环境可以让这个项目的依赖独立保存，不影响系统 Python，也不影响其他项目。

### 3. 上传后文件保存在哪里？

原始上传文件会保存到：

```text
uploads/
```

处理后的文件会保存到：

```text
processed/
```

### 4. 撤销功能能撤销几步？

当前版本只支持撤销一步，也就是回退到本次处理前的数据。

## 当前版本说明

这是项目的 `v1` 版本，重点是完成完整主流程：

```text
上传 CSV -> 预览 CSV -> 处理 CSV -> 保存结果 -> 下载结果
```

后续可以继续扩展：

- 支持 Excel 文件
- 支持多列批量处理
- 增加更多数据处理方式
- 增加更完整的页面样式
- 增加自动化测试
