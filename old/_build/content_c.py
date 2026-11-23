# -*- coding: utf-8 -*-
"""投资学 · 单元 8-10：资产定价"""

UNITS = [
{
 'id': 8, 'file': 'unit/8.html', 'icon': '8', 'group': '资产定价',
 'title': '指数模型', 'tag': 'Chapter 8',
 'subtitle': '单因素模型 · 证券特征线 · 风险分解 · 分散化极限 · 信息比率',
 'source': '8 Index Models.pdf',
 'desc': '用共同因素解释证券协变性，大幅减少组合构建所需估计量',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本章知识框架</div>
  <div class="mindmap"><div class="mindmap-center">指数模型</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、动机</div><ul class="branch-body">
        <li>马科维茨模型需 n(n+3)/2 个估计量</li>
        <li>50 支股票需 1325 个估计量</li>
        <li>相关系数误差可导致负方差</li>
        <li>无法提供风险溢价的预测方法</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、模型方程</div><ul class="branch-body">
        <li>r_i = E(r_i) + β_i F + e_i</li>
        <li>单指数模型以 r_m 代替 F</li>
        <li>R_i = α_i + β_i R_m + e_i</li>
        <li>证券特征线 SCL</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、风险分解</div><ul class="branch-body">
        <li>σ²_i = β²_i σ²_m + σ²(e_i)</li>
        <li>Cov(R_i, R_j) = β_i β_j σ²_m</li>
        <li>分散化使残差方差趋于 0</li>
        <li>系统风险不可分散</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、组合构建</div><ul class="branch-body">
        <li>积极组合 + 市场指数组合</li>
        <li>信息比率 IR = α_A / σ(e_A)</li>
        <li>S_H² = S_m² + IR²</li>
        <li>九个步骤确定最优权重</li>
      </ul></div>
    </div>
  </div>
  <div class="lead">因素模型认为证券之间的关联性来自共同外部经济因素同时影响各种证券，因此从共同影响因素入手，而不是像马科维茨理论那样直接估计所有协方差。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">核心概念卡片</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">市场风险</div><div class="def">又称系统风险、不可分散风险，来源于经济周期、通胀、资源成本、利率和汇率，<em>分散化之后仍然保留</em>。</div></div>
    <div class="concept-item"><div class="term">个体风险</div><div class="def">又称企业特定风险、非系统风险、可分散风险，只影响特定企业发行的证券，可通过分散化消除。</div></div>
    <div class="concept-item"><div class="term">因素 β</div><div class="def">证券收益对共同宏观因素的敏感系数，β_i = Cov(r_i, F) ÷ σ²_F。</div></div>
    <div class="concept-item"><div class="term">证券特征线 SCL</div><div class="def">证券超额收益对市场超额收益的回归线 R_i = α_i + β_i R_m + e_i，截距为 α、斜率为 β。</div></div>
    <div class="concept-item"><div class="term">α 的含义</div><div class="def">市场超额收益为 0 时股票的期望收益，代表来源于企业私有信息的增量风险溢价。</div></div>
    <div class="concept-item"><div class="term">信息比率 IR</div><div class="def">积极组合的 α 与其残差标准差之比，度量通过证券分析获得的额外收益。</div></div>
    <div class="concept-item"><div class="term">因素组合</div><div class="def">跟踪某一特定宏观风险来源、该因素 β 为 1 而其余因素 β 为 0 的组合。</div></div>
    <div class="concept-item"><div class="term">可决系数 R²</div><div class="def">证券收益方差中能被市场指数解释的比例，R² = β²σ²_m ÷ (β²σ²_m + σ²_e)。</div></div>
  </div>
 '''),
 ('topics', '🔍 专题内容', r'''
  <div class="sec-title">一、马科维茨模型的三个缺陷</div>
  <div class="formula-box"><div class="formula-name">估计量数量对比</div><div class="formula-body">马科维茨全协方差模型：n + n + n(n−1)/2 = n(n+3)/2
单指数模型：n 个 α、n 个 β、n 个残差方差 + E(R_m) + σ_m = 3n + 2</div><div class="formula-note">n = 50 时，前者 1325 个估计量、后者 152 个估计量。</div></div>
  <div class="card"><div class="card-title">相关系数估计误差导致负方差的例子</div>
    <p>三种资产 A、B、C 标准差均为 20%，ρ_AB = 0.90、ρ_AC = 0.90、ρ_BC = 0.00。构造组合 r_P = r_A − r_B + r_C：</p>
    <p>σ²_P = 0.2² + 0.2² + 0.2² − 2×0.9×0.2×0.2 − 2×0.9×0.2×0.2 + 0 = −0.024，方差为负，与实际不符。此外全协方差模型只利用历史数据，无法提供证券风险溢价的预测方法。</p>
  </div>
  <div class="sec-title">二、单因素模型与单指数模型</div>
  <div class="formula-box"><div class="formula-name">从收益分解到单因素模型</div><div class="formula-body">r_i = E(r_i) + m_i + e_i ，  m_i = β_i F
r_i = E(r_i) + β_i F + e_i
单指数模型：r_i = α_i + β_i r_m + e_i</div><div class="formula-note">E(m_i) = E(e_i) = 0；F 是宏观因素的意外波动，r_m 为市场指数收益率；E(e_i, r_m) = 0，Cov(e_i, e_j) = 0。</div></div>
  <div class="formula-box"><div class="formula-name">风险溢价形式与证券特征线</div><div class="formula-body">R_i = r_i − r_f ，  R_m = r_m − r_f
R_i = α_i + β_i R_m + e_i
E(R_i) = α_i + β_i E(R_m)
σ²_i = β²_i σ²_m + σ²(e_i)
Cov(R_i, R_j) = β_i β_j σ²_m</div><div class="formula-note">总风险 = 系统性方差 + 非系统方差；任意两只证券的协方差仅由它们的 β 决定，因为残差之间互不相关。</div></div>
  <div class="card"><p>参数用 OLS 估计：R_i(t) = α_i + β_i R_m(t) + e_i(t)，β̂ = Cov(R_m, R_i) ÷ σ²_m，α̂ = R̄_i − β̂ R̄_m。样本量越大，估计越精确。</p></div>
  <div class="sec-title">三、分散化极限</div>
  <div class="formula-box"><div class="formula-name">等权重组合的残差方差</div><div class="formula-body">σ²(e_P) = Σ (1/n)² σ²(e_i) = σ̄²(e) ÷ n
lim(n→∞) σ²(e_P) = 0 ，  lim(n→∞) σ²_P = β²_P σ²_m</div><div class="formula-note">分散化只能消除非系统风险，组合方差收敛到系统性风险，不可再分散。</div></div>
  <div class="sec-title">四、HP 证券特征线估计案例</div>
  <div class="card"><p>样本为信息技术板块惠普与戴尔、零售板块塔吉特与沃尔玛、能源板块英国石油与壳牌六只股票，以及标准普尔 500 指数与国库券 2001 年 4 月至 2006 年 3 月的月度收益率，共 60 组样本。市场超额收益月度均值 −0.60%、标准差 4.97%；HP 超额收益月度均值 1.75%、标准差 3.32%。</p></div>
  <div class="formula-box"><div class="formula-name">HP 回归结果</div><div class="formula-body">R_HP(t) = 0.0086 + 2.0348 R_S&amp;P500(t) + e_HP(t)
            (0.8719)   (7.9898)
α̂ = 0.0086 ， β̂ = 2.0348 ， S(α̂) = 0.0099 ， t(α̂) = 0.87 ， t(β̂) = 7.989</div></div>
  <div class="card"><p>方差分析：TSS = 0.7162、ESS = 0.3752、RSS = 0.3410；R² = 0.3752 ÷ 0.7162 = 0.5239，调整后 R² = 0.5157。说明标准普尔 500 指数解释了 HP 收益方差约 52%。残差方差估计 0.0059。各板块超额收益波动性：信息技术行业最大，零售次之，能源最小。</p></div>
  <div class="sec-title">五、信息比率与最优组合</div>
  <div class="formula-box"><div class="formula-name">信息比率与夏普比率的关系</div><div class="formula-body">IR = α_A ÷ σ(e_A)
S_H² = S_m² + IR²</div><div class="formula-note">S_m 是市场指数组合的夏普比率，投资者无法改变；要最大化组合夏普比率，必须最大化积极组合的信息比率。</div></div>
  <div class="formula-box"><div class="formula-name">积极组合权重与最优权重</div><div class="formula-body">w_i* = [α_i ÷ σ²(e_i)] ÷ Σ_j [α_j ÷ σ²(e_j)]
IR = [Σ (α_i ÷ σ(e_i))²]^0.5
w_A* = w_A⁰ ÷ [1 + (1 − β_A) w_A⁰] ，  w_A⁰ = α_A σ²_m ÷ [σ²(e_A) E(R_m)]</div><div class="formula-note">α 为负的证券在最优组合中应取空头；若不允许卖空则剔除，权重为 0。当且仅当所有证券 α 均为 0 时，市场指数组合即最优有效组合。</div></div>
  <div class="steps">
    <div class="step">确定市场组合的风险溢价与标准差、每只证券的 α、β 与残差方差。</div>
    <div class="step">计算积极组合中每只证券的原始头寸 w_i⁰ = α_i ÷ σ²(e_i)。</div>
    <div class="step">调整原始头寸使权重之和为 1。</div>
    <div class="step">计算积极组合的 α_A = Σ w_i α_i 与 σ²(e_A) = Σ w_i² σ²(e_i)。</div>
    <div class="step">计算积极组合原始头寸 w_A⁰ = (α_A ÷ σ²(e_A)) ÷ (E(R_m) ÷ σ²_m)。</div>
    <div class="step">计算积极组合的 β_A = Σ w_i β_i。</div>
    <div class="step">调整得 w_A* = w_A⁰ ÷ [1 + (1 − β_A) w_A⁰]。</div>
    <div class="step">计算最优风险资产组合权重 w_i = w_A* · w_i*，市场组合权重 w_m* = 1 − w_A*。</div>
    <div class="step">计算 E(R_H) = w_A* α_A + (w_A* β_A + w_m*) E(R_m) 与 σ²_H = (w_A* β_A + w_m*)² σ²_m + (w_A*)² σ²(e_A)。</div>
  </div>
  <div class="sec-title">六、数值例题</div>
  <div class="card"><div class="card-title">例题一：三只股票组成的市场，满足单指数模型</div>
    <p>市值 A = 3000、B = 1940、C = 1360；平均超额收益 A = 10%、B = 2%、C = 17%；β_A = 1.0、β_B = 0.2；σ_m = 25%；σ_B = 30%。</p>
    <p>市值权重 w_A = 3000 ÷ 6300 = 47.62%、w_B = 30.79%、w_C = 21.59%；市场组合平均超额收益 = 0.4762×10% + 0.3079×2% + 0.2159×17% = 9.05%。</p>
    <p>Cov(R_B, R_m) = 0.2 × 0.25² = 0.0125；Cov(R_A, R_B) = 1.0 × 0.2 × 0.25² = 0.0125。</p>
    <p>σ²_B = 0.2² × 0.25² + σ²(e_B) = 0.0025 + σ²(e_B) = 0.09，故系统风险 0.0025、企业特定风险 0.0875。</p>
  </div>
  <div class="card"><div class="card-title">例题二：两只股票 R_A = 1.0% + 0.9R_m + e_A，R_B = −2.0% + 1.1R_m + e_B</div>
    <p>σ_m = 20%、σ(e_A) = 30%、σ(e_B) = 10%。σ²_A = 0.9²×0.2² + 0.3² = 0.1224，σ_A = 35%；σ²_B = 1.1²×0.2² + 0.1² = 0.0584，σ_B = 24%；Cov(R_A, R_B) = 0.9×1.1×0.2² = 0.0396。</p>
    <p>等权重组合 β_P = 1.0，系统风险 = 0.04，σ²(e_P) = (0.3² + 0.1²) ÷ 4 = 0.025，σ(e_P) = 15.8%。</p>
  </div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="sec-title">重点问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么单指数模型能大幅减少估计量？</div><div class="qa-a"><span class="ans-tag">参考答案</span>单指数模型假定证券之间只通过共同市场因素相关，残差互不相关，因此不必估计所有两两协方差，只需 n 个 α、n 个 β、n 个残差方差加上市场组合的期望收益与标准差，共 3n+2 个估计量，而全协方差模型需 n(n+3)/2 个。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">单因素模型与单指数模型的区别是什么？</div><div class="qa-a"><span class="ans-tag">参考答案</span>单因素模型的 F 是任意共同宏观因素的意外波动；单指数模型把 F 具体化为市场指数收益率 r_m，从而可用指数数据与回归直接估计 β 和残差方差。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么分散化无法消除系统风险？</div><div class="qa-a"><span class="ans-tag">参考答案</span>等权重组合的残差方差为平均残差方差除以 n，随 n 增大趋于 0；但系统部分 β²_P σ²_m 与所有证券共同相关，不随证券数量下降，因此组合方差最终收敛到系统风险。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">信息比率在组合构建中起什么作用？</div><div class="qa-a"><span class="ans-tag">参考答案</span>由 S_H² = S_m² + IR² 可知，市场指数组合的夏普比率是既定的，积极组合只能通过提高信息比率 α_A ÷ σ(e_A) 改善整体组合；α 为负的证券应取空头，不允许卖空时剔除。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">证券特征线与证券市场线是同一条线吗？</div><div class="qa-a"><span class="ans-tag">参考答案</span>不是。证券特征线是超额收益对市场超额收益的时间序列回归线，截距 α、斜率 β；证券市场线是均衡状态下期望收益与 β 的横截面关系，截距为无风险利率。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">练习题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>n = 50 时，马科维茨模型与单指数模型各需多少估计量？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>全协方差模型 n(n+3)/2 = 50×53÷2 = 1325；单指数模型 3n+2 = 152。其中期望收益 50、方差 50、协方差 1225。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>β_i = 1.2、σ_m = 25%、σ_i = 40%。该证券的系统方差与残差方差各是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>系统方差 = 1.2² × 0.25² = 0.09；总方差 = 0.4² = 0.16；残差方差 = 0.16 − 0.09 = 0.07。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>β_A = 0.8、β_B = 1.5、σ_m = 20%，求两只证券超额收益的协方差。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>Cov(R_A, R_B) = 0.8 × 1.5 × 0.2² = 0.048。残差之间不相关，故协方差只由 β 与市场方差决定。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>HP 回归中 TSS = 0.7162、ESS = 0.3752，求 R² 并解释其含义。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>R² = 0.3752 ÷ 0.7162 = 0.5239。标准普尔 500 指数解释了 HP 超额收益方差约 52%，其余约 48% 为公司特有风险。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>市场组合夏普比率 S_m = 0.4，积极组合 α_A = 3%、残差标准差 σ(e_A) = 6%。最优组合夏普比率是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>IR = 3% ÷ 6% = 0.5；S_H² = 0.4² + 0.5² = 0.41，S_H ≈ 0.64。积极组合的信息比率提升了整体夏普比率。</div></div>
 '''),
 ('key', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="card"><ul class="styled">
    <li>3n+2 与 n(n+3)/2 的估计量对比。</li>
    <li>σ²_i = β²_i σ²_m + σ²(e_i) 与协方差公式。</li>
    <li>信息比率、S_H² = S_m² + IR²、九个步骤。</li>
    <li>α 为负取空头、所有 α 为 0 时市场组合最优。</li>
  </ul></div>
  <div class="sec-title">易错辨析</div>
  <div class="alert alert-red"><strong>F 是因素的意外波动，不是因素水平值。</strong>E(F) = 0，模型中的 βF 表示非预期冲击带来的收益。</div>
  <div class="alert alert-gold"><strong>SCL 与 SML 不是同一条线。</strong>前者是时间序列回归，后者是均衡定价关系。</div>
  <div class="alert alert-blue"><strong>指数模型理论上不如全协方差模型，但估计误差更小。</strong>累积误差可能使全协方差模型的实际组合反而更差。</div>
 '''),
 ],
},
{
 'id': 9, 'file': 'unit/9.html', 'icon': '9', 'group': '资产定价',
 'title': '资本资产定价模型', 'tag': 'Chapter 9',
 'subtitle': '模型假设 · 市场组合 · 证券市场线 · β 与 α · 模型扩展',
 'source': '9 Capital Asset Pricing Model.pdf',
 'desc': '均衡状态下风险与期望收益的关系，以及用 SML 判断证券定价',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本章知识框架</div>
  <div class="mindmap"><div class="mindmap-center">CAPM</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、基本假设</div><ul class="branch-body">
        <li>大量价格接受者、单一投资期限</li>
        <li>仅公开交易金融资产、可无限分割</li>
        <li>无税收与交易成本、信息免费</li>
        <li>均值—方差优化、同质期望</li>
        <li>可按无风险利率无限制借贷</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、市场组合</div><ul class="branch-body">
        <li>包含市场上所有证券</li>
        <li>权重为市值比例</li>
        <li>夏普比率最大、CML 相切于 M</li>
        <li>实践中用指数近似</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、证券市场线</div><ul class="branch-body">
        <li>β_i = Cov(r_i, r_M) ÷ σ²_M</li>
        <li>E(r_i) = r_f + β_i[E(r_M) − r_f]</li>
        <li>风险价格与风险数量</li>
        <li>α 与低估、高估判定</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、扩展与检验</div><ul class="branch-body">
        <li>零贝塔 CAPM、非交易资产</li>
        <li>跨期多要素、消费 CAPM</li>
        <li>税收与流动性</li>
        <li>低 β 正 α、高 β 负 α</li>
      </ul></div>
    </div>
  </div>
  <div class="lead">CAPM 是市场均衡模型，刻画均衡状态下资产风险与期望收益之间的关系：只有系统风险获得补偿，非系统风险与收益无关。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">核心概念卡片</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">市场组合 M</div><div class="def">均衡状态下由市场上所有证券构成、权重为<em>市值比例</em>的组合；风险有效分散，方差即整个市场的系统风险。</div></div>
    <div class="concept-item"><div class="term">证券市场线 SML</div><div class="def">E(r_i) = r_f + β_i[E(r_M) − r_f]，描述任意证券或组合的期望收益与系统风险的线性关系。</div></div>
    <div class="concept-item"><div class="term">β 系数</div><div class="def">β_i = Cov(r_i, r_M) ÷ σ²_M = ρ_im σ_i ÷ σ_M，测度证券超额收益与市场组合超额收益的同步变动程度。</div></div>
    <div class="concept-item"><div class="term">α 系数</div><div class="def">实际期望收益减去 CAPM 给出的正常期望收益；α &gt; 0 表示低估应买入，α &lt; 0 表示高估。</div></div>
    <div class="concept-item"><div class="term">风险价格</div><div class="def">[E(r_M) − r_f] ÷ σ²_M，单位协方差风险所要求的补偿；风险数量为 σ_im。</div></div>
    <div class="concept-item"><div class="term">同质期望</div><div class="def">所有投资者获得相同信息、用同一方法估计，得到相同的期望收益、方差与协方差。</div></div>
    <div class="concept-item"><div class="term">零贝塔组合</div><div class="def">与市场组合协方差为 0 的组合，位于最小方差集下半部，在零贝塔 CAPM 中替代无风险资产。</div></div>
    <div class="concept-item"><div class="term">流动性折价</div><div class="def">资产以公平市价快速出售的难易程度所带来的价格折让，可能导致较高的必要回报率。</div></div>
  </div>
 '''),
 ('topics', '🔍 专题内容', r'''
  <div class="sec-title">一、CAL、CML 与夏普比率</div>
  <div class="formula-box"><div class="formula-name">资本配置线与资本市场线</div><div class="formula-body">CAL: E(r_C) = r_f + [(E(r_P) − r_f) ÷ σ_P] × σ_C
CML: E(r_C) = r_f + [(E(r_M) − r_f) ÷ σ_M] × σ_C
S_P = [E(r_P) − r_f] ÷ σ_P</div><div class="formula-note">CAL 针对任意风险组合 P，CML 针对市场组合 M；单只证券不可能落在 CML 上，需要证券市场线刻画。</div></div>
  <div class="sec-title">二、SML 推导要点</div>
  <div class="card"><ol class="styled">
    <li>均衡市场上只有系统风险得到补偿，有效组合的非系统风险已被完全分散。</li>
    <li>单个证券总风险中只有对市场组合方差有贡献的部分获得收益回报，即 σ_im = Cov(r_i, r_M)。</li>
    <li>构造组合 G = x·M + (1−x)·i，曲线 iM 与有效集必相切于 M 点。</li>
    <li>令曲线 iM 在 x = 1 处的斜率等于 CML 斜率 [E(r_M) − r_f] ÷ σ_M，解出 SML。</li>
  </ol></div>
  <div class="formula-box"><div class="formula-name">证券市场线与组合 β</div><div class="formula-body">E(r_i) = r_f + β_i [E(r_M) − r_f]
β_i = σ_im ÷ σ²_M = ρ_im σ_i ÷ σ_M
β_P = Σ w_i β_i ，  E(r_P) = r_f + β_P [E(r_M) − r_f]</div><div class="formula-note">具有相同协方差的证券必位于 SML 上同一位置，应提供相同期望收益率；组合 β 是各证券 β 的加权平均。</div></div>
  <div class="card"><p>β &lt; 1 称防御性证券，β = 1 为中性，β &gt; 1 为攻击性（激进）证券。SML 纵轴截距为 r_f，市场组合对应 β = 1、收益 E(r_M)。</p></div>
  <div class="sec-title">三、CML 与 SML 对比</div>
  <table><tr><th>比较项</th><th>资本市场线 CML</th><th>证券市场线 SML</th></tr>
    <tr><td>横轴风险</td><td>标准差 σ（总风险）</td><td>β（系统风险）</td></tr>
    <tr><td>描述对象</td><td>无风险资产与市场组合构成的有效组合</td><td>任意单个证券与任意组合</td></tr>
    <tr><td>位置</td><td>只有有效组合落在线上，单只证券在线下</td><td>均衡时所有证券与组合都落在线上</td></tr>
    <tr><td>斜率</td><td>[E(r_M) − r_f] ÷ σ_M</td><td>E(r_M) − r_f</td></tr>
    <tr><td>截距</td><td>r_f</td><td>r_f</td></tr>
  </table>
  <div class="sec-title">四、α 与定价判定</div>
  <div class="formula-box"><div class="formula-name">正常期望收益与 α</div><div class="formula-body">E(r_正) = r_f + β_i [E(r_M) − r_f]
α_i = E(r_实) − E(r_正)</div><div class="formula-note">α &gt; 0 低估应买入；α &lt; 0 高估应剔除；α = 0 正确定价，位于 SML 上。均衡状态下所有证券 α = 0。</div></div>
  <div class="sec-title">五、数值例题</div>
  <div class="card"><div class="card-title">例题一：求 β 与 SML 期望收益</div>
    <p>r_f = 6%，E(r_M) = 12%，σ_M = 12%；证券 A 与市场的相关系数 0.9、标准差 20%；证券 B 相关系数 0.8、标准差 9%。</p>
    <p>β_A = 0.9 × 0.20 ÷ 0.12 = 1.5；β_B = 0.8 × 0.09 ÷ 0.12 = 0.6。</p>
    <p>SML：E(r_i) = 0.06 + 0.06β_i；E(r_A) = 0.06 + 0.06 × 1.5 = 15%；E(r_B) = 0.06 + 0.06 × 0.6 = 9.6%。</p>
  </div>
  <div class="card"><div class="card-title">例题二：用 SML 求 α</div>
    <p>市场组合收益率 14%、r_f = 6%、β = 1.2：E(r_正) = 0.06 + 0.08 × 1.2 = 15.6%。若判断实际收益率为 17%，则 α = 17% − 15.6% = 1.4%，价格被低估。</p>
  </div>
  <div class="card"><div class="card-title">例题三：两只股票定价判定</div>
    <p>r_f = 5%、E(r_M) = 11.5%、β_F = 1.5、β_G = 0.8；预测收益 F = 13.25%、G = 11.25%。</p>
    <p>E(r_F) = 0.05 + 0.065 × 1.5 = 14.75%，α_F = 13.25% − 14.75% = −1.5%（高估）；E(r_G) = 0.05 + 0.065 × 0.8 = 10.2%，α_G = 11.25% − 10.2% = +1.05%（低估）。</p>
  </div>
  <div class="card"><div class="card-title">例题四：XYZ 与 ABC</div>
    <p>E(r_M) = 11%、r_f = 5%；XYZ 期望收益 12%、β = 1；ABC 期望收益 13%、β = 1.5。</p>
    <p>SML：E(r_i) = 0.05 + 0.06β_i；E(r_XYZ) = 11%、α_XYZ = +1%（低估）；E(r_ABC) = 14%、α_ABC = −1%（高估）；应选择被低估的 XYZ。</p>
  </div>
  <div class="card"><div class="card-title">例题五：投资决策与要求收益率</div>
    <p>r_f = 8%、E(r_M) = 16%、项目 β = 1.3：要求收益率 = 0.08 + 0.08 × 1.3 = 18.4%。项目预期 IRR = 19% &gt; 18.4%，可以投资；IRR 小于或等于 18.4% 的项目应拒绝。</p>
  </div>
  <div class="sec-title">六、CAPM 与指数模型的关系</div>
  <div class="card"><p>CAPM 要求市场组合为均值—方差有效组合，指数模型不限定市场状态。两者 β 完全相同；单指数模型多出截距 α_i，可看作证券在一般市场状态下的期望收益与均衡状态下的期望收益之差。当 α_i = 0 时两者一致，因此 <strong>CAPM 是单指数模型在市场均衡状态下的特例</strong>。</p></div>
  <div class="sec-title">七、主要扩展形式</div>
  <table><tr><th>扩展</th><th>放松的假设与结论</th></tr>
    <tr><td>零贝塔 CAPM（Black, 1972）</td><td>不存在无风险资产；E(r_i) = E(r_m) + β_iM[E(r_M) − E(r_m)]，r_m 为伴随零贝塔组合收益</td></tr>
    <tr><td>非交易资产（Mayers, 1972）</td><td>引入人力资本价值 P_H 与人力资本超额回报 R_H，均衡关系含 Cov(R_i, R_H) 项</td></tr>
    <tr><td>跨期多要素 CAPM（Merton）</td><td>加入未来收入、物价等 K 个风险源：E(R_i) = β_im E(R_M) + Σ β_ij E(R_j)</td></tr>
    <tr><td>基于消费的 CAPM</td><td>以消费组合替代市场组合：E(r_i) = r_f + β_iC[E(r_C) − r_f]</td></tr>
    <tr><td>存在税收的 CAPM</td><td>分红税率高于资本利得税，SML 加入股息率与税收负担 λ 项</td></tr>
    <tr><td>流动性与 CAPM</td><td>非流动性折价导致较高收益率；Amihud 与 Mendelson 发现流动性最差股票年收益平均高出 8.5 个百分点</td></tr>
  </table>
  <div class="alert alert-blue">实证检验总体呈现「低 β 值证券有正的 α 值，高 β 值证券有负的 α 值」。Miller 和 Scholes 证明，即使 CAPM 完全成立，计量问题也可能导致人们拒绝 CAPM。</div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="sec-title">重点问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么市场组合必定是均值—方差有效的？</div><div class="qa-a"><span class="ans-tag">参考答案</span>均衡状态下所有投资者按同质期望持有相同的风险资产组合，且该组合包含所有证券、权重为市值比例。若它不是切点组合，就会存在夏普比率更高的组合，与「所有人都持有 M」的均衡结论矛盾，因此 CML 与风险资产有效集必相切于 M。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">CML 与 SML 的根本区别是什么？</div><div class="qa-a"><span class="ans-tag">参考答案</span>CML 以总风险 σ 为横轴，只描述无风险资产与市场组合构成的有效组合；SML 以系统风险 β 为横轴，适用于任意单个证券与组合。单只证券只能位于 CML 之下，但均衡时应落在 SML 上。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么衡量单只证券风险要用协方差而不是标准差？</div><div class="qa-a"><span class="ans-tag">参考答案</span>市场组合方差等于所有证券与市场组合协方差的加权平均；非系统风险可通过分散化消除，不获得收益补偿。因此只有对有效组合标准差有贡献的协方差部分才应被定价，总风险高的证券未必有高期望收益。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">α 为正为什么意味着价格被低估？</div><div class="qa-a"><span class="ans-tag">参考答案</span>α = 实际期望收益 − CAPM 正常期望收益。α &gt; 0 说明该证券在相同 β 下能提供超出均衡水平的收益，即当前价格偏低；买入后价格上升、超额收益下降，直至 α 回到 0 达到均衡。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">CAPM 与单指数模型是什么关系？</div><div class="qa-a"><span class="ans-tag">参考答案</span>两者 β 计算相同；指数模型多一个截距 α_i，描述均衡或非均衡的一般市场状态。当 α_i = 0 时两者完全一致，故 CAPM 是单指数模型在市场均衡状态下的特例。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">练习题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>r_f = 5%、E(r_M) = 11%、β = 1.4，按 CAPM 计算的期望收益率是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>E(r) = 5% + 1.4 × (11% − 5%) = 13.4%。风险溢价与 β 成正比。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>某股票与市场组合的相关系数 0.75、标准差 24%，市场组合标准差 16%。β 是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>β = 0.75 × 0.24 ÷ 0.16 = 1.125。β 同时取决于相关系数、自身波动与市场波动。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>组合由权重 60% 的 β = 1.2 与权重 40% 的 β = 0.7 两只证券构成，组合 β 是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>β_P = 0.6 × 1.2 + 0.4 × 0.7 = 1.0。组合 β 是各证券 β 的加权平均。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>r_f = 4%、市场风险溢价 7%、某股票 β = 1.3，分析师预测收益 14%。α 是多少，应如何操作？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>正常收益 = 4% + 1.3 × 7% = 13.1%；α = 14% − 13.1% = 0.9% &gt; 0，价格被低估，应买入。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>「β = 0 的证券期望收益等于 0」是否正确？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>不正确。β = 0 时 E(r) = r_f，证券仍获得无风险收益率；只有超额风险溢价为零。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>项目 β = 1.5、r_f = 6%、E(r_M) = 12%，项目 IRR = 14%。是否投资？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>要求收益率 = 6% + 1.5 × 6% = 15%；IRR 14% 低于 15%，应拒绝。CAPM 要求收益率是项目 IRR 的最低门槛。</div></div>
 '''),
 ('key', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="card"><ul class="styled">
    <li>SML 方程、β 的三种写法、组合 β 加权平均。</li>
    <li>α 判定：大于 0 低估、小于 0 高估、等于 0 均衡。</li>
    <li>CML 与 SML 的横轴、对象、斜率差异。</li>
    <li>要求收益率与项目 IRR 的投资决策边界。</li>
  </ul></div>
  <div class="sec-title">易错辨析</div>
  <div class="alert alert-red"><strong>总风险高不等于期望收益高。</strong>只有与市场组合的协方差部分被定价。</div>
  <div class="alert alert-gold"><strong>CML 不能给单只证券定价。</strong>单只证券含非系统风险，只能位于 CML 之下。</div>
  <div class="alert alert-blue"><strong>「实证拒绝 CAPM」不等于模型无用。</strong>市场组合替代指标、计量偏差都会影响检验结论，CAPM 仍是广泛使用的定价基准。</div>
 '''),
 ],
},
{
 'id': 10, 'file': 'unit/10.html', 'icon': '10', 'group': '资产定价',
 'title': '套利定价与多因素模型', 'tag': 'Chapter 10',
 'subtitle': '因素模型 · 无套利条件 · 套利组合 · APT 与 CAPM · Fama-French',
 'source': '10 Arbitrage Pricing Theory and Multifactor Models of Risk and Return.pdf',
 'desc': '从无套利推出期望收益—贝塔关系，并扩展到多因素模型',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本章知识框架</div>
  <div class="mindmap"><div class="mindmap-center">APT 与多因素模型</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、因素模型</div><ul class="branch-body">
        <li>r_i = E(r_i) + β_i F + e_i</li>
        <li>F 是宏观因素的意外波动</li>
        <li>双因素：GDP 增长、利率</li>
        <li>多因素证券市场线</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、无套利</div><ul class="branch-body">
        <li>Ross 1976 提出 APT</li>
        <li>三条主要假设</li>
        <li>套利组合：零投资、无风险、正利润</li>
        <li>一价定律</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、APT 的 SML</div><ul class="branch-body">
        <li>完全分散化组合 α = 0</li>
        <li>E(R_P) = β_P × RP_F</li>
        <li>个体证券允许偏离 SML</li>
        <li>因素组合构造</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、对比与扩展</div><ul class="branch-body">
        <li>APT 无需识别市场组合</li>
        <li>CAPM 依赖均值—方差有效性</li>
        <li>Chen、Roll、Ross 五因素</li>
        <li>Fama-French 三因素</li>
      </ul></div>
    </div>
  </div>
  <div class="lead">APT 与 CAPM 一样预测联系期望收益与风险的证券市场线，但得出 SML 的思路完全不同：APT 靠无套利，CAPM 靠市场均衡与均值—方差有效性。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">核心概念卡片</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">因素 β</div><div class="def">又称因素敏感度、因子载荷，衡量证券收益对某个宏观因素<em>意外波动</em>的敏感程度。</div></div>
    <div class="concept-item"><div class="term">因素风险溢价</div><div class="def">承担一单位某因素风险敞口所要求的补偿，多因素 SML 中为 RP_j。</div></div>
    <div class="concept-item"><div class="term">套利机会</div><div class="def">投资者不需要净投资就能赚取无风险利润的机会，即能构造获得确定利润的零投资组合。</div></div>
    <div class="concept-item"><div class="term">一价定律</div><div class="def">若两种资产在所有经济相关方面等价，则它们应有相同的市场价格。</div></div>
    <div class="concept-item"><div class="term">完全分散化组合</div><div class="def">证券数量足够多、各权重足够小，残差方差 σ²(e_P) ≈ 0 的组合。</div></div>
    <div class="concept-item"><div class="term">因素组合</div><div class="def">一个因素的 β 为 1、其余所有因素 β 为 0 的组合，跟踪某一特定宏观风险来源。</div></div>
    <div class="concept-item"><div class="term">SMB</div><div class="def">Small Minus Big，小市值分散化组合收益减大市值分散化组合收益，代表规模因子。</div></div>
    <div class="concept-item"><div class="term">HML</div><div class="def">High Minus Low，高账面市值比组合收益减低账面市值比组合收益，代表价值因子。</div></div>
  </div>
 '''),
 ('topics', '🔍 专题内容', r'''
  <div class="sec-title">一、多因素模型与多因素 SML</div>
  <div class="formula-box"><div class="formula-name">单因素与双因素模型</div><div class="formula-body">单因素：r_i = E(r_i) + β_i F + e_i
双因素：r_i = E(r_i) + β_iGDP F_GDP + β_iIR F_IR + e_i
多因素 SML：E(r_i) = r_f + β_iGDP RP_GDP + β_iIR RP_IR</div><div class="formula-note">F 为宏观因素的意外（E(F) = 0），可能为正、负或 0；e_i 为公司特有扰动。期望收益 = 无风险收益率 + 各「因子 β × 因子风险溢价」之和。</div></div>
  <div class="card"><div class="card-title">例题：东北航空双因素模型</div>
    <p>估计结果：预期收益率 13.3%；GDP 相对预期每增长一个百分点，股票收益平均增长 1.2%；利率在预期之外每上升一个百分点，股票收益平均降低 0.3%，即 r = 13.3% + 1.2F_GDP − 0.3F_IR + e。</p>
    <p>设 GDP 风险溢价 6%、利率风险溢价 −7%、无风险利率 4%：E(r) = 4% + 1.2×6% + (−0.3)×(−7%) = 4% + 7.2% + 2.1% = 13.3%，与估计的预期收益率一致。</p>
  </div>
  <div class="sec-title">二、APT 三条假设与套利条件</div>
  <div class="card"><ol class="styled">
    <li>证券收益可以由因素模型描述。</li>
    <li>市场上有足够多的证券来分散掉非系统风险。</li>
    <li>运行良好的证券市场不允许套利机会持续存在。</li>
  </ol></div>
  <div class="formula-box"><div class="formula-name">套利组合三个条件</div><div class="formula-body">零投资：  Σ w_i = 0
无因素风险：Σ w_i β_i = 0 ，且 σ²(e_P) = Σ w_i² σ²(e_i) ≈ 0
确定正利润：E(R_P) = Σ w_i a_i + E(R_F) Σ w_i β_i = Σ w_i a_i &gt; 0</div><div class="formula-note">因 Σ w_i β_i = 0，因素项消失，只需 Σ w_i a_i &gt; 0。零投资通过卖空至少一项资产并买入其他资产实现。</div></div>
  <div class="card"><p>例题一：卖空 100 万证券 B、买入 100 万证券 A，两者 β 均为 1，构成零净投资且无因素风险，若收益不同即可获得无风险利润。</p>
    <p>例题二：卖空组合 C（β = 0.5、期望收益 6%），用所得构建同等风险、更高收益的组合 D（50% 证券 A + 50% 无风险资产，β_D = 0.5），可获得套利利润 1%。</p></div>
  <div class="sec-title">三、APT 的证券市场线</div>
  <div class="formula-box"><div class="formula-name">单因素 APT</div><div class="formula-body">β_P = [E(r_P) − r_f] ÷ [E(r_M) − r_f]
E(R_P) = β_P × RP_F</div><div class="formula-note">RP_F = E(r_M) − r_f 为因子风险溢价；所有完全分散化组合的 α 必然为 0。APT 适用于完全分散化组合，个别证券有可能出现错误定价而偏离 SML。</div></div>
  <div class="sec-title">四、APT 与 CAPM 对比</div>
  <table><tr><th>比较项</th><th>APT</th><th>CAPM</th></tr>
    <tr><td>均衡含义</td><td>没有套利机会</td><td>市场均衡 + 均值—方差有效</td></tr>
    <tr><td>恢复均衡的力量</td><td>少数投资者发现套利机会即可</td><td>所有投资者按均值—方差优化行动</td></tr>
    <tr><td>是否需要市场组合</td><td>不需要识别真实市场组合</td><td>必须依赖市场组合</td></tr>
    <tr><td>适用范围</td><td>充分分散化的组合；个股允许偏离</td><td>所有资产</td></tr>
    <tr><td>因素数量</td><td>可扩展到多因素</td><td>单因素为主</td></tr>
  </table>
  <div class="sec-title">五、寻找因素与多因素模型</div>
  <div class="card"><p>Chen、Roll 和 Ross 使用工业产量、预期通货膨胀、未预期通货膨胀、长期公司债券相对长期政府债券的超额收益、长期政府债券相对国库券的超额收益五个宏观因素。Fama 和 French 使用公司特征代表系统性风险因素。</p></div>
  <div class="formula-box"><div class="formula-name">Fama-French 三因素模型</div><div class="formula-body">r_it = α_i + β_iM R_Mt + β_iSMB SMB_t + β_iHML HML_t + e_it</div><div class="formula-note">R_Mt 为市场组合超额收益；SMB = Small Minus Big（规模），HML = High Minus Low（账面市值比）；β 为对应因子载荷。需要考察的核心问题是这些公司特征是否与实际但未知的系统性风险因素相关。</div></div>
  <div class="formula-box"><div class="formula-name">多因素 CAPM 与 APT 的分工</div><div class="formula-body">E(r_i) = r_f + β_iM [E(r_M) − r_f] + β_iE [E(r_E) − r_f]</div><div class="formula-note">多因素 CAPM 的风险因素来源于大量投资者认为重要到需要对冲的风险来源；APT 对到哪里寻找被定价的风险来源并未作出说明。</div></div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="sec-title">重点问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">APT 的三条主要假设是什么？</div><div class="qa-a"><span class="ans-tag">参考答案</span>证券收益可以由因素模型描述；市场上有足够多的证券来分散掉非系统风险；运行良好的证券市场不允许套利机会持续存在。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">套利组合必须同时满足哪三个条件？</div><div class="qa-a"><span class="ans-tag">参考答案</span>零投资（Σw_i = 0）、无因素风险（Σw_iβ_i = 0 且充分分散使残差方差趋于 0）、确定的正利润（Σw_i a_i &gt; 0）。三者缺一不可。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">APT 与 CAPM 在适用范围上有何差别？</div><div class="qa-a"><span class="ans-tag">参考答案</span>APT 靠无套利推出，结论只对充分分散化的组合成立，个别证券允许错误定价而偏离 SML；CAPM 靠市场均衡与均值—方差有效性推出，要求所有资产都落在 SML 上。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么 APT 不需要识别真实市场组合？</div><div class="qa-a"><span class="ans-tag">参考答案</span>APT 从「充分分散化组合无套利」直接推出期望超额收益与因子 β 的线性关系，只需知道有哪些系统因素及其风险溢价，不依赖某个内生的、不可观测的市场组合是否均值—方差有效。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">负的因子风险溢价意味着什么？</div><div class="qa-a"><span class="ans-tag">参考答案</span>该因素上升对收益不利，承担该因素正暴露的证券要求较低的期望收益；若证券对该因素的 β 为负，负溢价乘以负载荷反而贡献正溢价，如东北航空例题中 −0.3 × (−7%) = +2.1%。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">练习题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>某股票双因素模型：r = 10% + 0.8F_GDP − 0.4F_IR + e，GDP 风险溢价 5%、利率风险溢价 −6%、r_f = 3%。多因素 SML 给出的期望收益率是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>E(r) = 3% + 0.8 × 5% + (−0.4) × (−6%) = 3% + 4% + 2.4% = 9.4%。与模型估计的 10% 不一致时存在定价偏离。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>某组合 w_A = 1、w_B = −1，β_A = β_B = 1.2，α_A = 2%、α_B = 0。该组合是否满足套利条件？利润是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>零投资 1 + (−1) = 0；因素风险 1×1.2 + (−1)×1.2 = 0；利润 = 1×2% + (−1)×0 = 2% &gt; 0。三个条件均满足，构成套利机会。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>单因素 APT 中，因子风险溢价 RP_F = 8%，某充分分散化组合 β_P = 1.5，其期望超额收益是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>E(R_P) = 1.5 × 8% = 12%。期望超额收益 = 风险大小 β_P × 因子风险溢价。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>Fama-French 三因素模型中的 SMB 与 HML 分别代表什么？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>SMB 是小市值分散化组合收益减大市值分散化组合收益，代表规模因子；HML 是高账面市值比组合收益减低账面市值比组合收益，代表价值因子。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>「APT 保证每一只个股都落在证券市场线上」是否正确？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>不正确。APT 的结论只对充分分散化组合成立，个别证券可能存在错误定价；CAPM 才要求所有资产都落在 SML 上。</div></div>
 '''),
 ('key', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="card"><ul class="styled">
    <li>多因素 SML：期望收益 = r_f + 各因子 β × 因子风险溢价之和。</li>
    <li>套利三条件与零投资组合的构造。</li>
    <li>APT 与 CAPM 在均衡机制、市场组合、适用范围上的差异。</li>
    <li>Fama-French 三因素方程与 SMB、HML 含义。</li>
  </ul></div>
  <div class="sec-title">易错辨析</div>
  <div class="alert alert-red"><strong>F 是意外波动而非水平值。</strong>E(F) = 0，模型解释的是未预期冲击带来的收益。</div>
  <div class="alert alert-gold"><strong>负因子溢价配负载荷得正贡献。</strong>符号判断是多因素计算题最常见的失分点。</div>
  <div class="alert alert-blue"><strong>APT 不指定因素来源。</strong>寻找被定价的风险因素需要额外的经济判断，Chen、Roll、Ross 与 Fama-French 给出了不同思路。</div>
 '''),
 ],
},
]
