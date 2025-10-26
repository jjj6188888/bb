from pyecharts.charts import Bar
from pyecharts import options as opts
from pyecharts.commons.utils import JsCode

# 示例数据
x_data = ["A", "B", "C", "D", "E", "F", "G"]
y_data = [10, 20, 30, 40, 50, 60, 70]

# 反转后的颜色列表
reversed_colors = ['#1C1C1C', '#00BFFF', '#9370DB', '#8B1A1A', '#FF0000', '#FFC1C1', '#90EE90']

# 创建柱状图
bar = Bar()

# 添加数据
bar.add_xaxis(x_data)
bar.add_yaxis("Series Name", y_data)

# 使用 JsCode 动态设置每个柱子的颜色
bar.set_series_opts(
    itemstyle_opts=opts.ItemStyleOpts(
        color=JsCode(
            """
            function(params) {
                var colorList = %s;
                return colorList[params.dataIndex];
            }
            """ % reversed_colors
        )
    )
)

# 设置全局配置
bar.set_global_opts(
    title_opts=opts.TitleOpts(title="柱状图示例 - 每个柱子不同颜色"),
    xaxis_opts=opts.AxisOpts(name="X轴"),
    yaxis_opts=opts.AxisOpts(name="Y轴"),
)

# 渲染图表（生成HTML文件）
bar.render("bar_chart.html")

# 直接在 Jupyter Notebook 中显示（如果需要）
# bar.render_notebook()