# -*- coding: utf-8 -*-
"""投资学 · 单元 5-7：风险与组合、证券分析"""

UNITS = [
{
 'id': 5, 'file': 'unit/5.html', 'icon': '5', 'group': '风险与组合',
 'title': '风险厌恶与资本配置', 'tag': 'Chapter 5',
 'subtitle': '持有期收益 · 均值—方差效用 · 无差异曲线 · 资本配置线 · 资本市场线',
 'source': '5 Risk Aversion and Capital Allocation.pdf',
 'desc': '风险偏好如何转化为无风险资产与风险组合之间的配置比例',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本章知识框架</div>
  <div class="mindmap"><div class="mindmap-center">风险厌恶与资本配置</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、收益与风险</div><ul class="branch-body">
        <li>持有期收益 = 现金收入 + 价格变化</li>
        <li>预期收益按概率加权</li>
        <li>标准差刻画不确定性</li>
        <li>风险溢价 = 预期收益 − 无风险利率</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、风险偏好</div><ul class="branch-body">
        <li>风险厌恶、风险中性、风险偏好</li>
        <li>均值—方差效用 U = E(r) − 0.5Aσ²</li>
        <li>风险厌恶系数 A 越大惩罚越强</li>
        <li>无差异曲线与切点选择</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、资本配置线</div><ul class="branch-body">
        <li>无风险资产 + 风险组合 P</li>
        <li>y ≤ 1 贷出，y > 1 借款加仓</li>
        <li>斜率即夏普比率</li>
        <li>借款利率较高时折线斜率下降</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、消极策略与 CML</div><ul class="branch-body">
        <li>市场组合 + 无风险资产</li>
        <li>CML 是特殊的 CAL</li>
        <li>只描述有效组合</li>
        <li>不能直接定价单只证券</li>
      </ul></div>
    </div>
  </div>
  <div class="flow"><span>估计 E(r_P)、σ_P</span><i>→</i><span>画出 CAL</span><i>→</i><span>叠加无差异曲线</span><i>→</i><span>求切点 y*</span><i>→</i><span>确定完整组合</span></div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">核心概念卡片</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">持有期收益</div><div class="def">持有期收益包括现金收入与价格变化两部分，除以期初价格即为<em>持有期收益率</em>。</div></div>
    <div class="concept-item"><div class="term">风险溢价</div><div class="def">风险资产预期收益超过无风险利率的部分，是承担不确定性所要求的补偿。</div></div>
    <div class="concept-item"><div class="term">风险厌恶系数 A</div><div class="def">效用模型中衡量投资者对<em>收益方差</em>敏感程度的参数；A 越大，同样波动带来的效用扣减越多。</div></div>
    <div class="concept-item"><div class="term">资本配置线（CAL）</div><div class="def">无风险资产与某个风险组合混合形成的风险—收益可行集合，斜率是单位总风险的超额预期收益。</div></div>
    <div class="concept-item"><div class="term">无差异曲线</div><div class="def">代表投资者效用相同的一组风险—收益组合；在均值—标准差图上向右上方倾斜且越陡表示越厌恶风险。</div></div>
    <div class="concept-item"><div class="term">资本市场线（CML）</div><div class="def">以市场组合和无风险资产构成的有效资本配置线，只适用于有效组合。</div></div>
    <div class="concept-item"><div class="term">消极投资策略</div><div class="def">不依赖逐只证券的主动分析，把市场组合与无风险资产按偏好混合。</div></div>
    <div class="concept-item"><div class="term">风险容忍</div><div class="def">投资者愿意为获得更高预期收益而接受的风险量，与风险厌恶程度反向相关。</div></div>
  </div>
 '''),
 ('topics', '🔍 专题内容', r'''
  <div class="sec-title">一、均值—方差效用与最优配置</div>
  <div class="formula-box"><div class="formula-name">均值—方差效用函数</div><div class="formula-body">U = E(r) − 0.5 × A × σ²</div><div class="formula-note">收益提高提升效用，方差在风险厌恶者的效用中形成扣减；A 越大，对波动的惩罚越强。</div></div>
  <div class="formula-box"><div class="formula-name">完整组合收益与风险</div><div class="formula-body">E(r_C) = r_f + y × [E(r_P) − r_f]
σ_C = y × σ_P</div><div class="formula-note">y 为投向风险组合 P 的比例。y &lt; 1 表示部分资金贷出（持有无风险资产），y &gt; 1 表示借款加仓；无风险资产标准差为 0。</div></div>
  <div class="formula-box"><div class="formula-name">CAL 斜率 / 夏普比率</div><div class="formula-body">S_P = [E(r_P) − r_f] ÷ σ_P</div><div class="formula-note">单位总风险对应的超额预期收益；比较不同风险组合时，斜率较高者提供更好的风险收益交换。</div></div>
  <div class="formula-box"><div class="formula-name">最优风险组合配置比例</div><div class="formula-body">y* = [E(r_P) − r_f] ÷ (A × σ_P²)</div><div class="formula-note">由效用最大化一阶条件得到；风险厌恶越强，投入风险组合的比例越低。</div></div>
  <div class="card"><div class="card-title">例题：风险组合 E(r_P) = 12%、σ_P = 20%、r_f = 4%，A = 3</div>
    <p>CAL 斜率 = (12% − 4%) ÷ 20% = 0.4。</p>
    <p>y* = (12% − 4%) ÷ (3 × 0.04) = 2/3 ≈ 66.7%，其余约 33.3% 配置于无风险资产；完整组合预期收益 = 4% + 0.667 × 8% = 9.33%，标准差 = 0.667 × 20% = 13.33%。</p>
  </div>
  <div class="sec-title">二、投资者类型与无差异曲线</div>
  <table><tr><th>类型</th><th>对风险的态度</th><th>效用特征</th></tr>
    <tr><td>风险厌恶</td><td>不会只因预期收益更高就接受任何风险</td><td>A &gt; 0，方差扣减效用</td></tr>
    <tr><td>风险中性</td><td>主要比较期望收益</td><td>A = 0，无差异曲线水平</td></tr>
    <tr><td>风险偏好</td><td>愿意为更高风险下注</td><td>A &lt; 0</td></tr>
  </table>
  <div class="card"><p>在均值—标准差图上，投资者选择可行资本配置线与其最高无差异曲线相切的位置。风险厌恶程度越高，无差异曲线越陡，切点越靠近无风险资产端。</p></div>
  <div class="sec-title">三、借贷利率不同时的 CAL</div>
  <div class="card"><p>借入资金通常要支付高于无风险利率的利率，因此 y &gt; 1 的借款区域斜率下降，资本配置线在切点处出现折点，不能简单假定借入与贷出条件完全对称。</p></div>
  <div class="sec-title">四、资本市场线与 CML 的适用范围</div>
  <div class="formula-box"><div class="formula-name">资本市场线</div><div class="formula-body">E(r_C) = r_f + [E(r_M) − r_f] ÷ σ_M × σ_C</div><div class="formula-note">市场组合 M 与无风险资产构成的有效组合落在 CML 上；单个证券含有可分散的非系统风险，只能位于 CML 之下。</div></div>
  <div class="alert alert-blue">CML 是以市场组合为风险资产的 CAL，描述有效组合的预期收益与<strong>总风险</strong>关系。评估单只证券的系统风险需要使用证券市场线等其他模型。</div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="sec-title">重点问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">效用函数中的风险厌恶系数 A 表示什么？</div><div class="qa-a"><span class="ans-tag">参考答案</span>A 表示投资者对收益方差的敏感程度。均值—方差效用常写作 U = E(r) − 0.5Aσ²；在预期收益和风险相同的情况下，A 越大，投资者越不愿接受波动。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">资本配置线（CAL）的斜率代表什么？</div><div class="qa-a"><span class="ans-tag">参考答案</span>CAL 斜率为风险组合的风险溢价除以其标准差，即夏普比率，表示每承担一单位总风险可获得多少超额预期收益。比较不同风险组合时，斜率较高者提供更好的风险收益交换。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">投资者如何在无风险资产和风险组合之间决定配置比例？</div><div class="qa-a"><span class="ans-tag">参考答案</span>先识别可行风险组合，再结合风险厌恶程度确定配置比例 y* = [E(r_P) − r_f] ÷ (Aσ_P²)。风险厌恶越强，投入风险组合的比例越低；若比例大于 1，意味着借入资金增加风险组合持仓。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">CAL 与 CML 的关系和适用范围是什么？</div><div class="qa-a"><span class="ans-tag">参考答案</span>CML 是以市场组合为风险组合时形成的特殊 CAL，描述有效组合的预期收益与总风险关系。它不能直接用来评估任意一只单独证券，因为单只证券还含可分散的非系统风险。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么完整组合标准差等于 y 乘以 σ_P？</div><div class="qa-a"><span class="ans-tag">参考答案</span>无风险资产标准差为 0，与风险组合的协方差也为 0，因此组合方差只剩 y²σ_P² 一项，开方即得 σ_C = yσ_P。预期收益同样按 y 线性加权。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">练习题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>风险组合预期收益 12%，无风险利率 4%，标准差 20%。资本配置线斜率是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>(12% − 4%) ÷ 20% = 0.4。斜率是单位总风险的风险溢价，等于该组合的夏普比率。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>风险厌恶系数 A = 3，风险组合预期收益 12%、无风险利率 4%、方差 0.04。投向风险组合的最优比例 y* 是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>y* = (12% − 4%) ÷ (3 × 0.04) = 2/3 ≈ 66.7%，其余约 33.3% 配置于无风险资产。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>「资本市场线可以直接告诉我们任何股票的合理收益率。」是否正确？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>不正确。CML 描述市场组合与无风险资产组成的有效组合，横轴风险是总标准差。单只股票不一定有效，还含有可分散的非系统风险。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>E(r_P) = 10%、r_f = 3%、σ_P = 15%、A = 4，求完整组合的预期收益与标准差。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>y* = (10% − 3%) ÷ (4 × 0.0225) = 0.7778；E(r_C) = 3% + 0.7778 × 7% = 8.44%；σ_C = 0.7778 × 15% = 11.67%。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>某投资组合 A = 2，U = E(r) − 0.5Aσ²。若组合预期收益 8%、标准差 20%，效用值是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>U = 0.08 − 0.5 × 2 × 0.2² = 0.08 − 0.04 = 0.04。风险扣减了 4 个百分点的效用。</div></div>
 '''),
 ('key', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="card"><ul class="styled">
    <li>U = E(r) − 0.5Aσ² 与 A 的含义。</li>
    <li>CAL 斜率 = 夏普比率；y* 公式与借款加仓解释。</li>
    <li>CML 与 CAL 的区别、CML 只适用于有效组合。</li>
  </ul></div>
  <div class="sec-title">易错辨析</div>
  <div class="alert alert-red"><strong>y* 公式分母是 Aσ²，不是 Aσ。</strong>方差与标准差的平方不要混用，否则结果会差一个量级。</div>
  <div class="alert alert-gold"><strong>CML 横轴是总风险 σ。</strong>它不能给单只证券定价；单只证券的系统风险要用 β 与证券市场线描述。</div>
 '''),
 ],
},
{
 'id': 6, 'file': 'unit/6.html', 'icon': '6', 'group': '风险与组合',
 'title': '最优风险资产组合', 'tag': 'Chapter 6',
 'subtitle': '协方差与相关系数 · 分散化 · 投资机会集 · 有效边界 · 分离定理',
 'source': '6 Optimal Risky Portfolios.pdf',
 'desc': '从资产间共同波动出发构造有效边界并识别切点组合',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本章知识框架</div>
  <div class="mindmap"><div class="mindmap-center">最优风险资产组合</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、组合风险来源</div><ul class="branch-body">
        <li>权重、各自方差、协方差</li>
        <li>相关系数 ρ 范围 −1 到 1</li>
        <li>组合标准差不等于标准差加权平均</li>
        <li>σ_P² = ΣΣ w_i w_j σ_ij</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、分散化</div><ul class="branch-body">
        <li>系统风险不可分散</li>
        <li>非系统风险可分散</li>
        <li>相关性越低分散效果越强</li>
        <li>保险原理与风险集合</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、机会集与有效边界</div><ul class="branch-body">
        <li>最小方差组合</li>
        <li>有效边界：不被支配的组合</li>
        <li>切点组合使 CAL 斜率最大</li>
        <li>夏普比率最大化</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、模型与定理</div><ul class="branch-body">
        <li>Markowitz 参数估计</li>
        <li>输入误差影响结果</li>
        <li>分离定理：两个决策分开</li>
        <li>先最优风险组合，再个人配置</li>
      </ul></div>
    </div>
  </div>
  <div class="lead">最优组合问题的关键不只是挑选单只证券，而是研究证券之间如何共同波动。通过分散化降低可分散风险，再在投资机会集中选择有效组合。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">核心概念卡片</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">协方差</div><div class="def">衡量两个资产收益共同偏离各自均值的方向和程度，是决定组合风险的关键项。</div></div>
    <div class="concept-item"><div class="term">相关系数 ρ</div><div class="def">标准化后的共同波动指标，范围为 <em>−1 到 1</em>；数值越低，分散化效果越强。</div></div>
    <div class="concept-item"><div class="term">有效边界</div><div class="def">所有可行组合中不被其他组合支配的风险—收益集合：给定风险下收益最高，或给定收益下风险最低。</div></div>
    <div class="concept-item"><div class="term">最小方差组合</div><div class="def">可行范围内方差最低的组合，只追求风险最小，不考虑预期收益与无风险利率。</div></div>
    <div class="concept-item"><div class="term">切点组合</div><div class="def">与从无风险利率出发的资本配置线相切、<em>夏普比率最高</em>的风险组合，即最优风险组合。</div></div>
    <div class="concept-item"><div class="term">分离定理</div><div class="def">将最优风险资产组合的识别，与个人在风险组合和无风险资产之间的比例选择分开。</div></div>
    <div class="concept-item"><div class="term">系统风险</div><div class="def">影响市场整体的共同冲击，无法仅靠增加证券数量消除。</div></div>
    <div class="concept-item"><div class="term">非系统风险</div><div class="def">公司特有的风险，可通过持有不同公司和行业的资产降低。</div></div>
  </div>
 '''),
 ('topics', '🔍 专题内容', r'''
  <div class="sec-title">一、两资产组合的收益与风险</div>
  <div class="formula-box"><div class="formula-name">组合预期收益与方差</div><div class="formula-body">E(r_P) = w_1 E(r_1) + w_2 E(r_2)
σ_P² = w_1²σ_1² + w_2²σ_2² + 2 w_1 w_2 ρ_12 σ_1 σ_2</div><div class="formula-note">权重和为 1；第三项为协方差项，决定分散化对组合方差的影响。ρ = 1 时无分散效果，ρ = −1 时可构造零方差组合。</div></div>
  <div class="card"><div class="card-title">例题：w₁ = 0.6、σ₁ = 20%；w₂ = 0.4、σ₂ = 10%；ρ = 0.25</div>
    <p>方差 = 0.6²×0.2² + 0.4²×0.1² + 2×0.6×0.4×0.25×0.2×0.1 = 0.0144 + 0.0016 + 0.0024 = 0.0184；标准差约 13.56%。</p>
    <p>若把标准差直接加权得 0.6×20% + 0.4×10% = 16%，会高估风险、忽略分散化收益。</p>
  </div>
  <div class="sec-title">二、分散化与风险分类</div>
  <div class="card"><ul class="styled">
    <li>把投资分散到不同公司和风险来源，可降低公司特有风险。</li>
    <li>市场共同冲击造成的系统风险无法仅靠增加证券数量消除。</li>
    <li>把大量相互独立或低相关的风险放在一起，单项波动可互相抵消；风险集合扩大时平均损失更可预测，但共同冲击仍保留。</li>
    <li>分散化效果还受资产相关性和共同冲击影响。</li>
  </ul></div>
  <div class="sec-title">三、投资机会集与有效边界</div>
  <div class="steps">
    <div class="step">估计每项资产的预期收益、方差和资产间协方差。</div>
    <div class="step">给定权重约束，构造所有可行组合，形成投资机会集。</div>
    <div class="step">在机会集中识别最小方差组合，并去掉被支配组合，得到有效边界。</div>
    <div class="step">引入无风险利率，寻找使资本配置线斜率（夏普比率）最大的切点组合。</div>
    <div class="step">由每位投资者按风险偏好决定切点组合与无风险资产的混合比例。</div>
  </div>
  <div class="formula-box"><div class="formula-name">风险资产组合的夏普比率</div><div class="formula-body">S_P = [E(r_P) − r_f] ÷ σ_P</div><div class="formula-note">最优风险组合使从无风险利率出发的 CAL 斜率最大；完整组合标准差 σ_C = yσ_P。</div></div>
  <div class="sec-title">四、最小方差组合与最优风险组合</div>
  <table><tr><th>比较项</th><th>最小方差组合</th><th>最优风险组合（切点组合）</th></tr>
    <tr><td>优化目标</td><td>最小化组合方差</td><td>最大化夏普比率</td></tr>
    <tr><td>是否考虑预期收益</td><td>否</td><td>是</td></tr>
    <tr><td>是否依赖无风险利率</td><td>否</td><td>是</td></tr>
    <tr><td>投资者是否都持有</td><td>不一定</td><td>分离定理下所有人持有同一组合</td></tr>
  </table>
  <div class="sec-title">五、Markowitz 模型与分离定理</div>
  <div class="alert alert-blue">分离定理：在模型假设成立时，风险资产组合的选择与个人风险偏好的选择可以分开——先确定共同的最优风险组合，再由每位投资者选择与无风险资产的混合比例。</div>
  <div class="card"><p>Markowitz 模型先估计每项资产的预期收益、方差和资产间协方差，再构造可行组合、形成有效边界，最后依据投资者偏好选取组合。输入参数的估计误差会影响结果。</p></div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="sec-title">重点问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">组合风险为什么不等于各资产标准差的加权平均？</div><div class="qa-a"><span class="ans-tag">参考答案</span>组合风险还包含资产收益之间的协方差项。资产不完全同向变动时，组合内的涨跌可以部分抵消；因此组合方差取决于权重、各自波动和相关性。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">分散化能消除哪些风险，不能消除哪些风险？</div><div class="qa-a"><span class="ans-tag">参考答案</span>持有不同公司和行业的资产可以降低公司特有的非系统风险；影响市场整体的系统风险无法仅靠增加持仓数量消除。分散化效果还受资产相关性和共同冲击影响。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">最小方差组合与最优风险组合有什么不同？</div><div class="qa-a"><span class="ans-tag">参考答案</span>最小方差组合只使组合方差达到可行范围内最低；最优风险组合还考虑无风险利率和预期收益，通常选择使资本配置线斜率（夏普比率）最大的切点组合。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">分离定理把投资决策分成哪两部分？</div><div class="qa-a"><span class="ans-tag">参考答案</span>先在给定市场参数下识别共同的最优风险组合；再由每位投资者根据自身风险偏好，决定该风险组合与无风险资产之间的配置比例。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">相关系数为 −1 时组合风险可以达到多少？</div><div class="qa-a"><span class="ans-tag">参考答案</span>两项资产完全负相关时，可通过选择权重使组合标准差降为 0，构造出无风险组合；权重按 w₁ = σ₂ ÷ (σ₁ + σ₂) 设置。现实中完全负相关极少见。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">练习题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>资产 A、B 的预期收益分别为 10% 和 5%，权重为 60% 和 40%。组合预期收益是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>0.6 × 10% + 0.4 × 5% = 8%。组合期望收益是各资产期望收益的加权平均。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>两资产组合：w₁ = 0.6、σ₁ = 20%；w₂ = 0.4、σ₂ = 10%；ρ = 0.25。组合标准差约为多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>方差 = 0.6²×0.2² + 0.4²×0.1² + 2×0.6×0.4×0.25×0.2×0.1 = 0.0184；标准差约 13.56%。必须计算协方差项，直接加权标准差会得到 16%。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>为什么最小方差组合未必是某个投资者的最优组合？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>因为投资者还要权衡预期收益和风险偏好。最低波动组合可能收益较低；投资者可能选择有效边界上更高风险、更高收益的组合，或把风险组合与无风险资产混合。风险最小与效用最大是不同的优化目标。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>两项资产标准差分别为 20% 和 10%，相关系数 ρ = 1。等权组合的标准差是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>ρ = 1 时组合标准差等于标准差加权平均：0.5 × 20% + 0.5 × 10% = 15%，没有任何分散化收益。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>切点组合与最小方差组合，在无风险利率上升时哪一个会变化？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>切点组合会变化，因为它依赖从无风险利率出发的 CAL 斜率；最小方差组合只由风险资产的方差与协方差决定，与无风险利率无关。</div></div>
 '''),
 ('key', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="card"><ul class="styled">
    <li>两资产组合方差公式与协方差项的符号。</li>
    <li>相关系数取值与分散化效果的关系。</li>
    <li>系统风险 / 非系统风险的判定。</li>
    <li>有效边界、切点组合、分离定理三个结论。</li>
  </ul></div>
  <div class="sec-title">易错辨析</div>
  <div class="alert alert-red"><strong>标准差不能直接加权。</strong>只有 ρ = 1 时加权才成立；一般情况必须加入 2w₁w₂ρσ₁σ₂ 项。</div>
  <div class="alert alert-gold"><strong>「分散化消除全部风险」是错的。</strong>随证券数量增加，组合方差收敛到不可分散的系统风险部分。</div>
  <div class="alert alert-blue"><strong>最小方差点不等于切点。</strong>加入无风险资产后，最优风险组合由夏普比率决定，通常不在最小方差处。</div>
 '''),
 ],
},
{
 'id': 7, 'file': 'unit/7.html', 'icon': '7', 'group': '证券分析',
 'title': '宏观·行业与财务报表分析', 'tag': 'Chapter 7',
 'subtitle': '自上而下框架 · 经济周期 · 行业结构 · 三大报表 · 杜邦与 EVA',
 'source': '7.宏观经济分析、行业分析·财务报表分析.pdf',
 'desc': '从宏观环境到行业结构再到财报质量与估值的完整分析链条',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本章知识框架</div>
  <div class="mindmap"><div class="mindmap-center">自上而下的证券分析</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、宏观层</div><ul class="branch-body">
        <li>GDP、就业、通胀、利率、赤字、信心</li>
        <li>需求冲击与供给冲击</li>
        <li>财政与货币政策传导</li>
        <li>经济周期与美林时钟</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、行业层</div><ul class="branch-body">
        <li>需求敏感性、经营杠杆、财务杠杆</li>
        <li>波特五力</li>
        <li>行业生命周期四阶段</li>
        <li>景气与板块轮动</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、公司层</div><ul class="branch-body">
        <li>三大报表勾稽关系</li>
        <li>会计盈余与经济盈余</li>
        <li>杜邦分解、ROA、ROE</li>
        <li>EVA 与盈利质量红旗</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、估值层</div><ul class="branch-body">
        <li>P = D ÷ r 永续贴现</li>
        <li>P/E、P/B、P/S 相对估值</li>
        <li>内在价值与安全边际</li>
        <li>生命周期适配估值方法</li>
      </ul></div>
    </div>
  </div>
  <div class="flow"><span>宏观定估值倍数</span><i>×</i><span>行业定盈利弹性</span><i>×</i><span>公司定竞争优势</span><i>→</i><span>价格与内在价值比较</span></div>
  <div class="lead">股价 = 盈利水平 × 估值倍数。利率与通胀是估值的分母，GDP 与就业是盈利的分子；分子决定企业赚多少，分母决定市场愿意给多少倍。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">核心概念卡片</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">需求冲击 / 供给冲击</div><div class="def">前者来自总需求变化（减税、降息、战争支出），GDP 与通胀同向；后者来自生产能力或成本变化（油价暴涨、疫情封控、芯片短缺），产出下降却物价上升。</div></div>
    <div class="concept-item"><div class="term">经营杠杆</div><div class="def">固定经营成本使销售变化对息税前利润产生放大作用，固定成本占比越高放大越强。</div></div>
    <div class="concept-item"><div class="term">财务杠杆</div><div class="def">债务和利息支出使经营成果变化进一步影响股东收益，高负债公司在下行期被利息进一步压垮。</div></div>
    <div class="concept-item"><div class="term">杜邦分析</div><div class="def">将 ROE 拆解为净利率、总资产周转率和权益乘数，辨别回报来自盈利、效率还是杠杆。</div></div>
    <div class="concept-item"><div class="term">经济增加值（EVA）</div><div class="def">从税后经营利润中扣除投入资本的机会成本，衡量企业是否创造<em>超过资本成本</em>的价值。</div></div>
    <div class="concept-item"><div class="term">会计盈余 / 经济盈余</div><div class="def">前者按准则确认的账面利润，受一次性损益与会计估计影响；后者是可持续、可重复的真实盈利能力。</div></div>
    <div class="concept-item"><div class="term">安全边际</div><div class="def">买入价格相对内在价值的折让，用于应对预测误差与不确定性。</div></div>
    <div class="concept-item"><div class="term">领先 / 同步 / 滞后指标</div><div class="def">领先指标先于经济转向（股指、M2、新订单），同步指标确认当前阶段（GDP、工业生产），滞后指标确认趋势（失业率、通胀）。</div></div>
  </div>
 '''),
 ('topics', '🔍 专题内容', r'''
  <div class="sec-title">一、六个宏观变量</div>
  <table><tr><th>变量</th><th>对市场的作用</th></tr>
    <tr><td>国内生产总值 GDP</td><td>经济总产出增速，高增长通常对应企业盈利整体向好</td></tr>
    <tr><td>失业率</td><td>下降改善消费与收入预期，顺周期</td></tr>
    <tr><td>通货膨胀</td><td>温和利好，失控则侵蚀估值、迫使加息</td></tr>
    <tr><td>利率水平</td><td>贴现率分母，利率上升压低未来现金流现值</td></tr>
    <tr><td>政府预算赤字</td><td>扩大则发债增多，挤压私人部门利率</td></tr>
    <tr><td>消费者信心</td><td>预期驱动消费，属领先指标</td></tr>
  </table>
  <div class="card"><div class="card-title">美国 CPI 通胀率与短期名义利率年代均值（%）</div>
  <table><tr><th>年代</th><th>1950s</th><th>1960s</th><th>1970s</th><th>1980s</th><th>1990s</th><th>2000s</th><th>2010s</th><th>2020s</th></tr>
    <tr><td>CPI 通胀率</td><td>2</td><td>2.5</td><td>7.1</td><td>5.6</td><td>3</td><td>2.6</td><td>1.8</td><td>4.1</td></tr>
    <tr><td>短期利率</td><td>2</td><td>4</td><td>6.8</td><td>9.8</td><td>5</td><td>3.1</td><td>0.6</td><td>3.5</td></tr>
  </table></div>
  <div class="formula-box"><div class="formula-name">跨境投资收益与永续估值</div><div class="formula-body">r_外币 = (1 + r_本币)(1 + r_汇率) − 1
P = D ÷ r</div><div class="formula-note">r_本币 为标的市场以本币计的收益率，r_汇率 为汇率变动率；P 为固定派息 D、贴现率 r 下的合理价格。</div></div>
  <div class="card"><p>例题：股票本币涨幅 +10%，本币兑美元贬值 8%，美元口径实际收益 = 1.10 × 0.92 − 1 = 1.2%。</p>
    <p>例题：永续分红每年 5 元，贴现率 8% 时合理价格 62.5 元，9% 时 55.6 元，10% 时 50.0 元；加息周期中成长股现金流更靠后，对贴现率最敏感。</p></div>
  <div class="sec-title">二、政策传导与经济周期</div>
  <div class="card"><p>货币政策传导链：政策利率 → 市场利率 → 投资消费 → 总需求 → 估值。三条渠道为利率渠道、信贷渠道、汇率渠道。财政政策工具包括政府支出、税收与转移支付，代价是挤出效应与时滞。</p></div>
  <div class="card"><div class="card-title">美林时钟</div>
  <table><tr><th>阶段</th><th>宏观特征</th><th>占优资产与行业</th></tr>
    <tr><td>复苏期</td><td>增长升、通胀低、货币宽</td><td>股票尤佳；券商、可选消费、成长</td></tr>
    <tr><td>过热期</td><td>增长高、通胀升、货币紧</td><td>商品、能源、原材料、工业</td></tr>
    <tr><td>滞胀期</td><td>增长降、通胀高</td><td>现金、必选消费、公用事业、医药</td></tr>
    <tr><td>衰退期</td><td>增长降、通胀低、货币松</td><td>债券最佳；高股息、公用事业</td></tr>
  </table></div>
  <div class="sec-title">三、行业结构与杠杆</div>
  <div class="formula-box"><div class="formula-name">经营杠杆与总杠杆</div><div class="formula-body">DOL = (ΔEBIT ÷ EBIT) ÷ (ΔQ ÷ Q) = 边际贡献 ÷ EBIT = Q(P − V) ÷ [Q(P − V) − F]
DTL = DOL × DFL = 边际贡献 ÷ (EBIT − I)</div><div class="formula-note">Q 为销量，P 为单价，V 为单位变动成本，F 为固定成本，I 为固定利息支出；EBIT 接近 0 时 DOL 趋向无穷大。</div></div>
  <div class="card"><div class="card-title">例题：两家公司初始营收均为 100</div>
  <table><tr><th>项目</th><th>A 钢铁（重资产）</th><th>B 软件（轻资产）</th></tr>
    <tr><td>固定成本</td><td>40</td><td>10</td></tr>
    <tr><td>初始 EBIT</td><td>20</td><td>30</td></tr>
    <tr><td>经营杠杆 DOL</td><td>3.0</td><td>1.33</td></tr>
    <tr><td>营收 −10% 后 EBIT</td><td>14（−30%）</td><td>26（−13%）</td></tr>
  </table>
  <p>沿用钢铁厂 F = 40、单位边际贡献 2：景气时 EBIT = 60、DOL = 1.7，销量降 10% 利润降 17%；衰退接近盈亏点时 EBIT = 5、DOL = 9.0，利润降 90%。</p></div>
  <div class="card"><div class="card-title">行业生命周期四阶段</div>
  <table><tr><th>阶段</th><th>销售增速</th><th>竞争格局</th><th>利润率</th></tr>
    <tr><td>导入期</td><td>缓慢起步，不确定性高</td><td>厂商少、技术未定</td><td>低或亏损</td></tr>
    <tr><td>成长期</td><td>高速扩张，远超 GDP</td><td>大量进入者</td><td>高且上升</td></tr>
    <tr><td>成熟期</td><td>增速接近 GDP</td><td>洗牌后寡头稳定</td><td>高但趋稳</td></tr>
    <tr><td>衰退期</td><td>萎缩、负增长</td><td>产能过剩、退出</td><td>低且压缩</td></tr>
  </table></div>
  <div class="card"><p>波特五力包括现有竞争、潜在进入者、替代品、供应商议价能力、购买者议价能力。以航空业为例：现有竞争很强、潜在进入者弱、替代品中等、供应商议价很强、购买者议价强，三力偏强使行业结构天然压缩利润。</p></div>
  <div class="sec-title">四、三大报表与盈余质量</div>
  <div class="card"><ul class="styled">
    <li>资产负债表是时点存量：资产 = 负债 + 股东权益。</li>
    <li>利润表记录期间经营成果，按权责发生制，可被会计估计调节。</li>
    <li>现金流量表说明现金如何产生和使用，是收付实现制，最难造假。</li>
    <li>勾稽关系：净利润扣除分红后进入留存收益；现金流量表解释货币资金变动。</li>
    <li>长期净利润必须与经营现金流匹配，否则利润有水分。</li>
  </ul></div>
  <div class="sec-title">五、杜邦分解、EVA 与估值</div>
  <div class="formula-box"><div class="formula-name">ROE 三因素与五因素分解</div><div class="formula-body">ROE = 净利率 × 总资产周转率 × 权益乘数
ROE = (净利润 ÷ 税前利润) × (税前利润 ÷ EBIT) × (EBIT ÷ 销售收入) × (销售收入 ÷ 总资产) × (总资产 ÷ 权益)</div><div class="formula-note">三因素分辨盈利、效率与杠杆；五因素进一步剥离税负负担与利息负担。</div></div>
  <div class="formula-box"><div class="formula-name">经济增加值与市场增加值</div><div class="formula-body">EVA = (ROIC − WACC) × 投入资本 = NOPAT − WACC × 投入资本
MVA = 市值 − 投入资本</div><div class="formula-note">ROIC 高于 WACC 时创造正的经济增加值；账面净利润为正但 ROIC 低于资本成本，公司仍在毁灭股东价值。</div></div>
  <div class="card"><div class="card-title">例题：三家公司 ROE 均为 15%，来源截然不同</div>
  <table><tr><th>公司类型</th><th>净利率</th><th>资产周转率</th><th>权益乘数</th><th>质量评价</th></tr>
    <tr><td>高端品牌型</td><td>20%</td><td>0.6</td><td>1.25</td><td>最优：靠定价权，低杠杆</td></tr>
    <tr><td>零售效率型</td><td>3%</td><td>2.0</td><td>2.5</td><td>良好：靠运营效率，利薄</td></tr>
    <tr><td>高杠杆金融型</td><td>10%</td><td>0.3</td><td>5.0</td><td>警惕：靠杠杆，衰退期危险</td></tr>
  </table>
  <p>验算：20%×0.6×1.25 = 3%×2.0×2.5 = 10%×0.3×5.0 = 15%。</p></div>
  <div class="card"><p>例题：A、B 两公司投入资本均为 1000 亿元、WACC = 8%（资本费用 80 亿元）。A 公司 NOPAT 120 亿元，EVA = +40 亿元；B 公司 NOPAT 60 亿元，EVA = −20 亿元，账面盈利却在毁灭价值。</p></div>
  <div class="sec-title">六、盈利质量四个红旗</div>
  <div class="card"><ol class="styled">
    <li>利润与现金流长期背离：净利润持续为正，经营现金流长期为负或远低于利润。</li>
    <li>应收与存货异常膨胀：增速远超收入增速，货可能压在渠道里。</li>
    <li>频繁变更会计估计：拉长折旧年限、降低减值计提以美化当期利润。</li>
    <li>非经常性损益占比过高：利润靠卖资产、政府补贴、投资收益支撑。</li>
  </ol></div>
  <div class="card"><p>康美药业案例呈现「存贷双高」「利润与现金背离」「中药材存货畸高」三个信号，最终被查实虚增货币资金近 300 亿元。会计利润只扣债务成本，EVA 把股东的机会成本补上。</p></div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="sec-title">重点问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">宏观经济如何影响股票的预期回报？</div><div class="qa-a"><span class="ans-tag">参考答案</span>宏观变量既影响企业收入、成本和融资条件，也影响利率与贴现率。增长预期可能推高盈利预期，利率上升则可能压低未来现金流现值；行业对周期、汇率和政策的敏感度不同，影响方向并不一致。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">分析行业时为什么要结合生命周期和竞争结构？</div><div class="qa-a"><span class="ans-tag">参考答案</span>生命周期帮助判断需求增长、进入退出和利润率可能如何变化；竞争结构分析识别议价能力、替代品、潜在进入者和竞争强度。两者共同说明行业利润能否持续，而不只是市场规模是否增长。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">三大财务报表如何互相验证？</div><div class="qa-a"><span class="ans-tag">参考答案</span>资产负债表展示某时点资产、负债和权益；利润表记录期间经营成果；现金流量表追踪现金来源和使用。利润增长应与应收、存货、负债和经营现金流相互印证，长期「有利润无现金」需要进一步检查。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">杜邦分析和 EVA 分别回答什么问题？</div><div class="qa-a"><span class="ans-tag">参考答案</span>杜邦分析把 ROE 拆为净利率、资产周转率和权益乘数，解释股东回报来自盈利、效率还是杠杆；EVA 将税后经营利润与投入资本成本比较，判断企业是否创造超过资金机会成本的经济价值。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么「好公司」不必然等于「好股票」？</div><div class="qa-a"><span class="ans-tag">参考答案</span>股票投资回报还取决于买入价格相对于未来现金流和风险是否合理。市场价格若已经反映过高预期，即使公司经营优秀，投资者仍可能获得偏低回报。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">需求冲击与供给冲击下的政策选择有何不同？</div><div class="qa-a"><span class="ans-tag">参考答案</span>需求扩张使产出与物价同向上升，政策可逆向收紧；供给成本冲击压低产出却推高物价，收紧加剧衰退、放松推高通胀，形成滞胀困境，是股票最难做的宏观环境。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">练习题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>某公司净利率 6%，总资产周转率 1.5，权益乘数 2。按杜邦分解，ROE 是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>ROE = 6% × 1.5 × 2 = 18%。杜邦分解把股东权益回报拆为利润率、资产效率和财务杠杆；权益乘数较高时还应检查负债风险。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>公司 NOPAT 为 120 万元，投入资本 1000 万元，WACC 为 10%。EVA 是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>EVA = 120 − 1000 × 10% = 20 万元。资本费用为 100 万元，经营利润超过资本费用 20 万元，EVA 为正。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>公司净利润显著增长，但应收账款和存货增速远高于收入，经营现金流持续为负。投资分析中应如何处理？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>暂不直接把利润增长视为高质量增长；应检查收入确认、回款周期、库存减值、销售政策和现金流转换能力，并与附注、同行及后续期间数据交叉验证。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>某永续分红股每年固定派息 5 元，贴现率由 8% 上升到 10%，合理价格变化多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>8% 时 P = 5 ÷ 0.08 = 62.5 元；10% 时 P = 5 ÷ 0.10 = 50 元，下降 12.5 元即 −20%。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>某公司边际贡献 60、EBIT 20，经营杠杆系数是多少？销量下降 10% 时 EBIT 下降多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>DOL = 60 ÷ 20 = 3.0；EBIT 下降 3.0 × 10% = 30%，由 20 降到 14。固定成本占比越高，利润对销量越敏感。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>股票本币涨幅 10%、本币贬值 8%，外币口径收益是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>(1 + 10%)(1 − 8%) − 1 = 1.2%。股价上涨的收益大部分被汇率贬值吞掉。</div></div>
 '''),
 ('key', '⭐ 重难点', r'''
  <div class="sec-title">六个核心判断</div>
  <div class="card"><ol class="styled">
    <li>股价 = 盈利（分子）× 估值倍数（分母）。</li>
    <li>宏观同时影响分子与分母；好公司买错时机仍亏。</li>
    <li>先分清需求冲击与供给冲击，再判断政策方向。</li>
    <li>ROE 要拆：靠利润率和周转率的好，靠杠杆的要警惕。</li>
    <li>利润要和经营现金流对照；正利润未必创造价值。</li>
    <li>周期拐点不可精确预测，永远留安全边际。</li>
  </ol></div>
  <div class="sec-title">易错辨析</div>
  <div class="alert alert-red"><strong>看到通胀就加息，在供给冲击下是危险的。</strong>供给冲击下收紧会加剧衰退，放松会推高通胀。</div>
  <div class="alert alert-gold"><strong>高 ROE 不等于高质量。</strong>权益乘数撑起来的 ROE 在衰退期会反向放大亏损。</div>
  <div class="alert alert-blue"><strong>报表分析回答「公司好不好」，不回答「现在便不便宜」。</strong>后者还需结合估值与宏观，比率要与历史、与同业双重比较。</div>
 '''),
 ],
},
]
