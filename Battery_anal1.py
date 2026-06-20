# battery_module_3d_diagram.py - 电池模组五部分3D结构图（交互版）
import streamlit as st
import plotly.graph_objects as go
import numpy as np

# ========== 页面配置 ==========
st.set_page_config(
    page_title="电池模组3D结构图 - 五部分拆解",
    page_icon="🔋",
    layout="wide"
)

st.title("🔋 电池模组五部分3D结构图")
st.markdown("**交互式三维拆解** — 鼠标拖拽旋转 · 滚轮缩放 · 悬停查看部件名称")
st.markdown("---")


# ============================================================
# 创建3D模组模型（五部分）
# ============================================================

def create_battery_module_3d(exploded_view=False, highlight_part=None):
    """创建电池模组3D模型"""

    fig = go.Figure()

    # ===== 几何参数 =====
    cell_w, cell_h, cell_d = 0.6, 1.2, 0.8
    gap = 0.08
    n_cells = 5
    total_width = n_cells * cell_w + (n_cells - 1) * gap

    # ===== 颜色定义 =====
    colors = {
        '端板': '#2c3e50',
        '电芯': '#4facfe',
        '泡棉': '#ff6b6b',
        '绑带': '#f39c12',
        '底板': '#2ecc71'
    }

    # ===== 1. 底板 (D) =====
    base_x = [-total_width / 2 - 0.3, total_width / 2 + 0.3]
    base_y = [-cell_d / 2 - 0.2, cell_d / 2 + 0.2]
    base_z = [-0.08, 0]

    # 底板 - 半透明实体
    fig.add_trace(go.Mesh3d(
        x=[base_x[0], base_x[1], base_x[1], base_x[0],
           base_x[0], base_x[1], base_x[1], base_x[0]],
        y=[base_y[0], base_y[0], base_y[1], base_y[1],
           base_y[0], base_y[0], base_y[1], base_y[1]],
        z=[base_z[0], base_z[0], base_z[0], base_z[0],
           base_z[1], base_z[1], base_z[1], base_z[1]],
        i=[0, 0, 0, 4, 4, 4],
        j=[1, 2, 3, 5, 6, 7],
        k=[2, 3, 0, 6, 7, 4],
        color=colors['底板'],
        opacity=0.6 if highlight_part != '底板' else 1.0,
        showscale=False,
        name='底板 (D)',
        hoverinfo='text',
        hovertext='底板/冷却板<br>功能: 散热 + 底部支撑'
    ))

    # 底板标签
    fig.add_trace(go.Scatter3d(
        x=[0], y=[0], z=[-0.15],
        mode='text',
        text=['底板 D'],
        textfont=dict(size=12, color=colors['底板']),
        showlegend=False,
        hoverinfo='skip'
    ))

    # ===== 2. 端板 (E) =====
    for side, x_offset in [(-1, -total_width / 2 - 0.15), (1, total_width / 2 + 0.15)]:
        end_x = x_offset
        end_w = 0.12

        fig.add_trace(go.Mesh3d(
            x=[end_x - end_w, end_x + end_w, end_x + end_w, end_x - end_w,
               end_x - end_w, end_x + end_w, end_x + end_w, end_x - end_w],
            y=[-cell_d / 2, -cell_d / 2, cell_d / 2, cell_d / 2,
               -cell_d / 2, -cell_d / 2, cell_d / 2, cell_d / 2],
            z=[0, 0, 0, 0, cell_h, cell_h, cell_h, cell_h],
            i=[0, 0, 0, 4, 4, 4],
            j=[1, 2, 3, 5, 6, 7],
            k=[2, 3, 0, 6, 7, 4],
            color=colors['端板'],
            opacity=0.9 if highlight_part != '端板' else 1.0,
            showscale=False,
            name=f'端板 (E)',
            hoverinfo='text',
            hovertext=f'端板 (E)<br>功能: 刚性约束<br>热膨胀力的传递终端'
        ))

    # 端板标签
    fig.add_trace(go.Scatter3d(
        x=[-total_width / 2 - 0.35, total_width / 2 + 0.35],
        y=[0, 0],
        z=[cell_h / 2, cell_h / 2],
        mode='text',
        text=['端板 E', '端板 E'],
        textfont=dict(size=12, color=colors['端板']),
        showlegend=False,
        hoverinfo='skip'
    ))

    # ===== 3. 电芯 (C) + 泡棉 (F) =====
    for i in range(n_cells):
        x_pos = -total_width / 2 + i * (cell_w + gap) + cell_w / 2

        # 电芯
        color_alpha = 0.8 if highlight_part != '电芯' else 1.0
        fig.add_trace(go.Mesh3d(
            x=[x_pos - cell_w / 2, x_pos + cell_w / 2, x_pos + cell_w / 2, x_pos - cell_w / 2,
               x_pos - cell_w / 2, x_pos + cell_w / 2, x_pos + cell_w / 2, x_pos - cell_w / 2],
            y=[-cell_d / 2, -cell_d / 2, cell_d / 2, cell_d / 2,
               -cell_d / 2, -cell_d / 2, cell_d / 2, cell_d / 2],
            z=[0, 0, 0, 0, cell_h, cell_h, cell_h, cell_h],
            i=[0, 0, 0, 4, 4, 4],
            j=[1, 2, 3, 5, 6, 7],
            k=[2, 3, 0, 6, 7, 4],
            color=colors['电芯'],
            opacity=color_alpha,
            showscale=False,
            name=f'电芯 {i + 1} (C)',
            hoverinfo='text',
            hovertext=f'电芯 {i + 1} (C)<br>质量: 0.8 kg<br>热膨胀源'
        ))

        # 电芯标签
        fig.add_trace(go.Scatter3d(
            x=[x_pos], y=[cell_d / 2 + 0.2], z=[cell_h / 2],
            mode='text',
            text=[f'C{i + 1}'],
            textfont=dict(size=10, color=colors['电芯']),
            showlegend=False,
            hoverinfo='skip'
        ))

        # 泡棉（电芯之间）
        if i < n_cells - 1:
            foam_x = x_pos + cell_w / 2
            fig.add_trace(go.Mesh3d(
                x=[foam_x, foam_x + gap, foam_x + gap, foam_x,
                   foam_x, foam_x + gap, foam_x + gap, foam_x],
                y=[-cell_d / 2 + 0.05, -cell_d / 2 + 0.05, cell_d / 2 - 0.05, cell_d / 2 - 0.05,
                   -cell_d / 2 + 0.05, -cell_d / 2 + 0.05, cell_d / 2 - 0.05, cell_d / 2 - 0.05],
                z=[0.1, 0.1, 0.1, 0.1, cell_h - 0.1, cell_h - 0.1, cell_h - 0.1, cell_h - 0.1],
                i=[0, 0, 0, 4, 4, 4],
                j=[1, 2, 3, 5, 6, 7],
                k=[2, 3, 0, 6, 7, 4],
                color=colors['泡棉'],
                opacity=0.7 if highlight_part != '泡棉' else 1.0,
                showscale=False,
                name=f'泡棉 {i + 1} (F)',
                hoverinfo='text',
                hovertext=f'泡棉 (F)<br>功能: 吸收膨胀<br>刚度随温度变化'
            ))

            # 泡棉标签
            fig.add_trace(go.Scatter3d(
                x=[foam_x + gap / 2], y=[-cell_d / 2 - 0.2], z=[cell_h / 2],
                mode='text',
                text=['F'],
                textfont=dict(size=9, color=colors['泡棉']),
                showlegend=False,
                hoverinfo='skip'
            ))

    # ===== 4. 绑带 (B) =====
    if highlight_part != '绑带' or True:
        for z_pos in [0.15, cell_h - 0.15]:
            # 顶部和底部的绑带
            for y_pos in [-cell_d / 2 - 0.15, cell_d / 2 + 0.15]:
                fig.add_trace(go.Scatter3d(
                    x=[-total_width / 2 - 0.25, total_width / 2 + 0.25],
                    y=[y_pos, y_pos],
                    z=[z_pos, z_pos],
                    mode='lines',
                    line=dict(color=colors['绑带'], width=6),
                    showlegend=False,
                    hoverinfo='text',
                    hovertext='绑带 (B)<br>功能: 施加预紧力'
                ))

    # 绑带标签
    fig.add_trace(go.Scatter3d(
        x=[total_width / 2 + 0.5], y=[cell_d / 2 + 0.35], z=[cell_h / 2],
        mode='text',
        text=['绑带 B'],
        textfont=dict(size=12, color=colors['绑带']),
        showlegend=False,
        hoverinfo='skip'
    ))

    # ===== 5. 标注五部分图例 =====
    legend_items = [
        ('端板 E', '#2c3e50', -total_width / 2 - 0.8, -cell_d / 2 - 0.6, cell_h + 0.2),
        ('电芯 C', '#4facfe', -total_width / 2 - 0.8, -cell_d / 2 - 0.6, cell_h - 0.1),
        ('泡棉 F', '#ff6b6b', -total_width / 2 - 0.8, -cell_d / 2 - 0.6, cell_h - 0.4),
        ('绑带 B', '#f39c12', -total_width / 2 - 0.8, -cell_d / 2 - 0.6, cell_h - 0.7),
        ('底板 D', '#2ecc71', -total_width / 2 - 0.8, -cell_d / 2 - 0.6, cell_h - 1.0),
    ]

    for i, (name, color, x, y, z) in enumerate(legend_items):
        fig.add_trace(go.Scatter3d(
            x=[-total_width / 2 - 0.8],
            y=[-cell_d / 2 - 0.5 - i * 0.25],
            z=[cell_h + 0.2 - i * 0.25],
            mode='markers+text',
            marker=dict(size=8, color=color),
            text=[name],
            textfont=dict(size=11, color=color),
            showlegend=False,
            hoverinfo='skip'
        ))

    # ===== 更新布局 =====
    fig.update_layout(
        scene=dict(
            xaxis=dict(title='X (堆叠方向)', showgrid=True, gridcolor='lightgray'),
            yaxis=dict(title='Y (宽度方向)', showgrid=True, gridcolor='lightgray'),
            zaxis=dict(title='Z (高度方向)', showgrid=True, gridcolor='lightgray'),
            aspectmode='manual',
            aspectratio=dict(x=2, y=0.8, z=1.2),
            camera=dict(
                eye=dict(x=1.8, y=1.8, z=1.2),
                center=dict(x=0, y=0, z=0.5)
            ),
            annotations=[
                dict(
                    x=0, y=0, z=-0.3,
                    text="<b>🔋 电池模组五部分结构</b><br>端板(E) | 电芯(C) | 泡棉(F) | 绑带(B) | 底板(D)",
                    showarrow=False,
                    font=dict(size=14, color='black')
                )
            ]
        ),
        height=700,
        margin=dict(l=0, r=0, t=0, b=0),
        showlegend=False
    )

    return fig


# ============================================================
# 交互控制面板
# ============================================================
col1, col2, col3 = st.columns([1, 1, 1])

with col1:
    exploded = st.checkbox("💥 爆炸视图 (拉开部件)", value=False)

with col2:
    highlight = st.selectbox(
        "🎯 高亮部件",
        ["全部", "端板 E", "电芯 C", "泡棉 F", "绑带 B", "底板 D"]
    )

with col3:
    auto_rotate = st.checkbox("🔄 自动旋转", value=True)

# ============================================================
# 生成并显示3D图
# ============================================================
fig = create_battery_module_3d(exploded, highlight if highlight != "全部" else None)

# 自动旋转
if auto_rotate:
    fig.update_layout(
        scene=dict(
            camera=dict(
                eye=dict(
                    x=2.0 * np.cos(np.radians(45)),
                    y=2.0 * np.sin(np.radians(45)),
                    z=1.2
                )
            )
        )
    )

st.plotly_chart(fig, use_container_width=True)

# ============================================================
# 五部分功能说明表
# ============================================================
st.markdown("---")
st.markdown("### 📋 五部分功能与热-振动角色")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown("""
    <div style="background:#2c3e50; color:white; padding:1rem; border-radius:10px; text-align:center;">
        <h3 style="margin:0;">端板</h3>
        <p style="margin:0.3rem 0; font-size:0.8rem;">E</p>
        <hr style="border-color:white;">
        <p style="font-size:0.85rem; text-align:left;">
        <b>功能：</b>刚性约束<br>
        <b>热-振角色：</b>热膨胀力传递终端
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="background:#4facfe; color:white; padding:1rem; border-radius:10px; text-align:center;">
        <h3 style="margin:0;">电芯</h3>
        <p style="margin:0.3rem 0; font-size:0.8rem;">C</p>
        <hr style="border-color:white;">
        <p style="font-size:0.85rem; text-align:left;">
        <b>功能：</b>储能单元<br>
        <b>热-振角色：</b>热源 + 质量源
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="background:#ff6b6b; color:white; padding:1rem; border-radius:10px; text-align:center;">
        <h3 style="margin:0;">泡棉</h3>
        <p style="margin:0.3rem 0; font-size:0.8rem;">F</p>
        <hr style="border-color:white;">
        <p style="font-size:0.85rem; text-align:left;">
        <b>功能：</b>缓冲吸胀<br>
        <b>热-振角色：</b>刚度调节器
        </p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div style="background:#f39c12; color:white; padding:1rem; border-radius:10px; text-align:center;">
        <h3 style="margin:0;">绑带</h3>
        <p style="margin:0.3rem 0; font-size:0.8rem;">B</p>
        <hr style="border-color:white;">
        <p style="font-size:0.85rem; text-align:left;">
        <b>功能：</b>施加预紧力<br>
        <b>热-振角色：</b>预紧力源
        </p>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div style="background:#2ecc71; color:white; padding:1rem; border-radius:10px; text-align:center;">
        <h3 style="margin:0;">底板</h3>
        <p style="margin:0.3rem 0; font-size:0.8rem;">D</p>
        <hr style="border-color:white;">
        <p style="font-size:0.85rem; text-align:left;">
        <b>功能：</b>散热+支撑<br>
        <b>热-振角色：</b>边界约束
        </p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# 热-振动耦合路径图
# ============================================================
st.markdown("---")
st.markdown("### 🔥 热-振动耦合路径（五部分协同）")

st.markdown("""发热(电芯 C)
→ 温升
→ 电芯膨胀(电芯 C)
→ 受端板(E)约束
→ 产生热膨胀力
→ 压缩泡棉(F)
→ 接触刚度 ↑
→ 模组固有频率漂移
→ 绑带(B)提供初始预紧力叠加
→ 底板(D)约束底面位移
→ 最终频率偏移 → 共振判定""")

# ============================================================
# 记忆口诀
# ============================================================
st.markdown("---")
st.success("💡 **记忆口诀：** 两端端板夹电芯，中间泡棉来缓冲，绑带捆扎固整体，底板散热保平安。")

# ============================================================
# 底部
# ============================================================
st.markdown("---")
st.caption("🔋 电池模组五部分3D结构图 | 交互式教学工具")