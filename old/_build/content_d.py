# -*- coding: utf-8 -*-
"""投资学 · 单元 11-13：有效市场、实证文献、速查"""

UNITS = [
{
 'id': 11, 'file': 'unit/11.html', 'icon': '11', 'group': '有效市场与专题',
 'title': '有效市场假说与行为金融', 'tag': 'Chapter 11',
 'subtitle': '随机漫步 · 三种有效形式 · 市场异象 · 前景理论 · 有限套利',
 'source': '11 Market Efficiency and Behavioral Finance.pdf',
 'desc': '有效市场的检验与异象，行为偏差对定价错误的解释及套利限制',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本章知识框架</div>
  <div class="mindmap"><div class="mindmap-center">有效市场与行为金融</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、有效市场</div><ul class="branch-body">
        <li>股价已反映所有已知信息</li>
        <li>随机漫步与无记忆性</li>
        <li>弱式、半强式、强式</li>
        <li>信息集层层包含</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、检验与异象</div><ul class="branch-body">
        <li>弱式：序列相关、动量与反转</li>
        <li>半强式：事件研究法</li>
        <li>强式：基金绩效与内部人交易</li>
        <li>规模、一月、价值、动量效应</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、行为偏差</div><ul class="branch-body">
        <li>预测错误、过度自信、保守</li>
        <li>框定偏差、心理账户</li>
        <li>后悔规避、前景理论</li>
        <li>权重函数与阿莱悖论</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、有限套利</div><ul class="branch-body">
        <li>基本面风险</li>
        <li>执行成本</li>
        <li>模型风险</li>
        <li>技术分析与基本面分析</li>
      </ul></div>
    </div>
  </div>
  <div class="lead">随机漫步描述的是：给定已有信息后，股价只对新信息作出反应；新信息一定不可预测，否则它就已经是当天信息的一部分并反映在价格里。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">核心概念卡片</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">有效市场假说</div><div class="def">股价已反映所有已知信息的观点；价格变化的随机性正是市场有效性的佐证，<em>没有免费的午餐</em>。</div></div>
    <div class="concept-item"><div class="term">随机漫步</div><div class="def">价格从一个阶段到下一阶段的变化随机，序列增量独立同分布；最简单的模型是二叉树模型。</div></div>
    <div class="concept-item"><div class="term">弱式有效</div><div class="def">证券价格已完全反映从历史交易数据中得到的信息，包括历史股价、交易量、未平仓量。</div></div>
    <div class="concept-item"><div class="term">半强式有效</div><div class="def">价格已完全反映所有公开可用信息，包括历史交易数据以及公司、行业、宏观层面的公开信息。</div></div>
    <div class="concept-item"><div class="term">强式有效</div><div class="def">价格已完全反映所有相关信息，包括历史交易信息、所有公开信息以及仅为内部人掌握的内幕信息。</div></div>
    <div class="concept-item"><div class="term">事件研究法</div><div class="def">研究公开信息公布时是否产生累计超额收益率，用于检验基于公开信息的投资能否产生超额收益。</div></div>
    <div class="concept-item"><div class="term">前景理论</div><div class="def">用价值函数替代效用函数、用权重替代概率；在参照点处，损失带来的价值变动远大于同等收益。</div></div>
    <div class="concept-item"><div class="term">有限套利</div><div class="def">基本面风险、执行成本与模型风险使套利者无法及时消除定价错误，异常收益得以持续。</div></div>
    <div class="concept-item"><div class="term">技术分析</div><div class="def">寻找股价起伏周期与预测模式；成功的关键是价格对基本供求要素反应迟钝，与有效市场观点相悖。</div></div>
    <div class="concept-item"><div class="term">基本面分析</div><div class="def">把所有影响未来现金流的因素折现相加得到最佳估值，与现有价格比较以发现错配的股票。</div></div>
  </div>
 '''),
 ('topics', '🔍 专题内容', r'''
  <div class="sec-title">一、理论脉络</div>
  <div class="timeline">
    <div class="tl-item"><div class="tl-date">1900 年</div><div class="tl-body">巴施里耶的博士论文《投机理论》对布朗运动作出数学定义，被视为有效市场理论与期权定价理论的共同起点。</div></div>
    <div class="tl-item"><div class="tl-date">1933 年</div><div class="tl-body">考尔斯在《股市预测家能预测吗？》中实证得出股市无法预测；沃金对商品价格作类似研究。</div></div>
    <div class="tl-item"><div class="tl-date">1953 年</div><div class="tl-body">肯德尔研究 19 种英国工业股票价格和棉花、小麦即期价格，发现价格像随机漫步，找不到可预测形式。</div></div>
    <div class="tl-item"><div class="tl-date">1959 年</div><div class="tl-body">Roberts 与奥斯本分别得出股价波动符合普通布朗运动、价格变化完全随机。</div></div>
    <div class="tl-item"><div class="tl-date">1965 年</div><div class="tl-body">Samuelson 发表价格随机涨落的两篇论文，强化价格变化的随机性证明。</div></div>
    <div class="tl-item"><div class="tl-date">2013 年</div><div class="tl-body">诺贝尔经济学奖授予 Fama、Hansen、Shiller：几天或几周后的价格无法预测，三五年后的长期走势可以预测。</div></div>
  </div>
  <div class="card"><p>理性预期理论由约翰·缪斯于上世纪 60 年代初提出：人们对未来的预期与依据一切可收集信息所做出的最优预测相同。格罗斯曼和斯蒂格里茨 1980 年提出的悖论说明市场不是完全有效的——若市场完全有效，就没有人愿意花费成本挖掘信息；若无人挖掘信息，市场又不可能有效。</p></div>
  <div class="sec-title">二、三类信息与三种有效形式</div>
  <table><tr><th>信息类别</th><th>内容</th><th>对应有效形式</th></tr>
    <tr><td>第Ⅰ类</td><td>所有公开可用信息 + 所有私人的、内部信息</td><td>强式有效</td></tr>
    <tr><td>第Ⅱ类</td><td>已公布的公开可用信息：国际金融、国内宏观、产业与公司层面公告</td><td>半强式有效</td></tr>
    <tr><td>第Ⅲ类</td><td>历史交易量、换手率、价格、收益率</td><td>弱式有效</td></tr>
  </table>
  <div class="alert alert-blue">强式包含的信息集最广，故强式成立必然包含弱式成立，弱式成立推不出强式成立。公司经理投资本公司股票获得高额收益不违背弱式有效，但违背强式有效。</div>
  <div class="sec-title">三、EMH 三道防线与假设</div>
  <div class="card"><ol class="styled">
    <li>所有投资者都是理性人，能够对证券进行理性评价。</li>
    <li>部分投资者非理性时，其交易的随机性彼此抵消，不形成系统价格偏差。</li>
    <li>即使非理性交易同向偏离，理性套利者的竞争也会使价格回归基本价值。</li>
  </ol>
  <p>有效市场假说的假设条件：信息成本为零、完全市场、完全理性。</p></div>
  <div class="sec-title">四、检验方法与市场异象</div>
  <table><tr><th>检验层次</th><th>方法</th><th>主要结论</th></tr>
    <tr><td>弱式有效</td><td>收益与价格序列自相关、短期动量与长期反转检验</td><td>存在周一效应、一月效应，小公司一月效应尤其明显</td></tr>
    <tr><td>半强式有效</td><td>事件研究法、组合排序法</td><td>规模效应、账面市值比效应、忽略公司效应、公司更名效应、盈余公告后漂移</td></tr>
    <tr><td>强式有效</td><td>共同基金绩效评估、内部人交易研究</td><td>美国大多数共同基金表现不比指数好；内部人拥有信息优势但程度很小，且信息很快传开</td></tr>
  </table>
  <div class="card"><p>Jaffe 基于 SEC 发布的《内部人交易官方摘要》6 年数据设计事件研究，测算内部人交易利润。1934 年《证券交易法案》禁止内部人持有股票不足 6 个月时通过交易本公司股票获利；持有超过 6 个月则允许获得交易利润。</p></div>
  <div class="card"><div class="card-title">共同基金绩效评估的五个结论</div><ul class="styled">
    <li>大基金表现通常不如小基金。</li>
    <li>换手率高的基金表现通常比换手率低的表现差。</li>
    <li>收取佣金的基金比不收取佣金的基金表现差。</li>
    <li>管理费高的基金比管理费低的基金表现差。</li>
    <li>美国大多数共同基金收益率不超过没有任何技术的投资组合（如指数基金）。</li>
  </ul></div>
  <div class="sec-title">五、行为金融三类解释</div>
  <table><tr><th>类别</th><th>核心命题</th><th>具体表现</th></tr>
    <tr><td>信息处理误差</td><td>投资者不能正确处理信息，无法正确推断未来收益的概率分布</td><td>预测错误、过度自信、保守、样本选择错误与代表性</td></tr>
    <tr><td>行为偏差</td><td>即使信息处理完美，也不能利用信息做出完全理性决策</td><td>框定偏差、心理账户、后悔规避、前景理论</td></tr>
    <tr><td>套利的限制</td><td>定价错误存在时，套利无法及时消除偏差</td><td>基本面风险、执行成本、模型风险</td></tr>
  </table>
  <div class="card"><p>前景理论由 Kahneman 与 Tversky 于 1979 年提出：用价值函数替代效用函数、用权重替代概率。权重函数描述人们在思维中扭曲概率，概率在心理上只有不可能发生、可能发生、确定发生三种。</p></div>
  <div class="card"><div class="card-title">阿莱悖论的两组前景选择</div>
    <p>第一组：25% 机会赢 3000 美元，或 20% 机会赢 4000 美元；第二组：100% 机会赢 3000 美元，或 80% 机会赢 4000 美元。人对结果确定的现象过度重视，因而不符合期望效用理论。</p>
  </div>
  <div class="card"><div class="card-title">框定偏差实验</div>
    <p>丢了价值 80 元的两张电影票，是否再花 80 元买票；与丢了 80 元现金，是否仍按原计划付款取票。人的思维把票与现金分别划入不同的心理账户，形成金钱框架与实物框架的区分。</p>
  </div>
  <div class="sec-title">六、主动与被动策略</div>
  <div class="card"><p>相信市场有效者成为被动投资者，消极投资者的需求催生指数基金；不相信市场有效性者成为主动投资者，采用技术分析法与基本面分析法。技术分析鼻祖是查尔斯·道，提出道氏理论；技术分析家也称图表分析家，认为价格调整到反映所有信息需要时间。积极投资者的研究本身正是有效市场形成的原因。</p></div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="sec-title">重点问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么股价的随机性反而是市场有效性的佐证？</div><div class="qa-a"><span class="ans-tag">参考答案</span>给定已有信息后，股价只对新信息作出反应；新信息若可预测，就已作为当天信息的一部分反映在价格中。因此价格随不可预测的新信息变动，表现出随机漫步。若股价可预测，投资者蜂拥购买会令价格立刻上升到正常水平。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">三种有效形式之间的包含关系是什么？</div><div class="qa-a"><span class="ans-tag">参考答案</span>强式有效的信息集最广，强式成立必然包含半强式与弱式成立；半强式成立包含弱式成立；弱式成立推不出半强式或强式成立。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">事件研究法如何检验半强式有效？</div><div class="qa-a"><span class="ans-tag">参考答案</span>考察公开信息公布后是否产生累计超额收益率。若市场半强式有效，价格应及时反映所有信息，好消息宣布后不会再有正超额收益；若公告后仍存在累计超额收益，则构成对半强式有效的拒绝。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">前景理论对传统金融理论做了哪两条修正？</div><div class="qa-a"><span class="ans-tag">参考答案</span>用价值函数替代效用函数、用权重替代概率。在参照点处，损失带来的价值变动远大于同等收益，因此投资者表现出损失厌恶，且会扭曲客观概率。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么定价错误可能长期存在？</div><div class="qa-a"><span class="ans-tag">参考答案</span>有限套利的三类限制使套利者无法及时纠正偏差：基本面风险使价格可能需要很久才回归真实价值；执行成本如交易费用与卖空期限限制套利；模型风险指可能使用了错误的定价模型。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">格罗斯曼—斯蒂格里茨悖论说明了什么？</div><div class="qa-a"><span class="ans-tag">参考答案</span>市场不是完全有效的：若市场完全有效，就没有套利者愿意付出成本挖掘信息；若无人挖掘信息，价格又无法反映信息。有效市场的成立以一定的市场无效性为前提。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">练习题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>公司经理买入本公司股票后获得高额收益，这违背哪种有效形式？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>违背强式有效（强式信息集含内幕信息），但不违背弱式有效，因为弱式只要求价格反映历史交易数据。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>盈余公告公布后股价仍持续漂移并产生超额收益，这构成对哪种有效形式的拒绝？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>半强式有效。公开信息公布后价格应及时、充分反应；持续的公告后漂移说明价格没有立即吸收公开信息。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>「小公司一月份收益率显著更高」属于哪类异象？主要挑战哪种有效形式？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>一月效应与小公司效应属于日历与规模异象，主要作为弱式有效与半强式有效检验中的反例；小公司一月效应尤其明显。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>心理账户与框定偏差有什么关系？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>心理账户是框定偏差的一种特定形式：人们把决策分开，将资金按风险与报酬划入不同部分，因而不愿动用原有资本；选择被描述的方式会影响决策。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>技术分析与基本面分析对价格调整速度的假设有何不同？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>技术分析认为价格调整到反映所有信息需要时间，因此历史价格中存在可预测模式；基本面分析把未来现金流折现得到内在价值，再与现有价格比较发现错配。有效市场观点认为价格即时反映信息。</div></div>
 '''),
 ('key', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="card"><ul class="styled">
    <li>三种有效形式对应的信息集与包含关系。</li>
    <li>事件研究法的判定逻辑：公告后有无累计超额收益。</li>
    <li>市场异象清单：规模、一月、动量、反转、账面市值比、盈余公告后漂移。</li>
    <li>行为金融三类解释与前景理论两条修正。</li>
  </ul></div>
  <div class="sec-title">易错辨析</div>
  <div class="alert alert-red"><strong>「有效市场意味着价格无法预测且不需分析」不严谨。</strong>积极投资者的信息挖掘正是价格有效的原因，市场有效性是竞争的结果而非前提。</div>
  <div class="alert alert-gold"><strong>强式有效成立包含弱式，反之不成立。</strong>信息集是层层包含关系，判断题常在这里设陷阱。</div>
  <div class="alert alert-blue"><strong>异象不等于可套利。</strong>风险补偿、定价错误与联合检验问题都会影响对检验结果的解释。</div>
 '''),
 ],
},
{
 'id': 12, 'file': 'unit/12.html', 'icon': '12', 'group': '有效市场与专题',
 'title': '资产定价实证模型', 'tag': 'Seminar',
 'subtitle': '五共同风险因子 · 三因素模型 · 五因子模型 · 因子构造 · 回归检验',
 'source': '三因素模型的论文.pdf',
 'desc': '从股票与债券的共同风险因子到盈利、投资因子的模型演进',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本章知识框架</div>
  <div class="mindmap"><div class="mindmap-center">资产定价实证模型</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、共同风险因子</div><ul class="branch-body">
        <li>三个股票市场因子</li>
        <li>两个债券市场因子</li>
        <li>TERM 期限风险、DEF 违约风险</li>
        <li>股票与债券通过期限结构联系</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、三因素模型</div><ul class="branch-body">
        <li>RM − RF、SMB、HML</li>
        <li>2×3 分组构造因子</li>
        <li>GRS 联合检验</li>
        <li>规模与账面市值比效应</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、五因子模型</div><ul class="branch-body">
        <li>加入 RMW 盈利因子</li>
        <li>加入 CMA 投资因子</li>
        <li>股利折现模型给出变量依据</li>
        <li>HML 冗余结论</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、检验与应用</div><ul class="branch-body">
        <li>时间序列回归截距应为 0</li>
        <li>平均绝对截距与 GRS 统计量</li>
        <li>组合选择、绩效评价</li>
        <li>事件研究异常收益、资本成本</li>
      </ul></div>
    </div>
  </div>
  <div class="lead">平均股票收益的横截面与 CAPM 的市场 β 关系很小，却与规模、账面市值比、盈利能力和投资等变量可靠相关，由此产生多因子定价模型。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">核心概念卡片</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">TERM</div><div class="def">长期政府债券收益 LTG 减一个月国库券利率 RF，代理<em>期限风险因子</em>。</div></div>
    <div class="concept-item"><div class="term">DEF</div><div class="def">长期公司债市场组合收益 CB 减长期政府债券收益 LTG，代理违约风险因子。</div></div>
    <div class="concept-item"><div class="term">SMB</div><div class="def">Small Minus Big：三个小股票组合收益的简单平均减三个大股票组合收益的简单平均。</div></div>
    <div class="concept-item"><div class="term">HML</div><div class="def">High Minus Low：两个高 BE/ME 组合收益均值减两个低 BE/ME 组合收益均值。</div></div>
    <div class="concept-item"><div class="term">RMW</div><div class="def">Robust Minus Weak：盈利能力稳健与疲弱的分散化组合收益之差。</div></div>
    <div class="concept-item"><div class="term">CMA</div><div class="def">Conservative Minus Aggressive：低投资（保守）与高投资（激进）公司股票组合收益之差。</div></div>
    <div class="concept-item"><div class="term">BE/ME</div><div class="def">公司普通股账面价值与市场价值之比，是价值效应的核心排序变量。</div></div>
    <div class="concept-item"><div class="term">GRS 检验</div><div class="def">Gibbons、Ross 与 Shanken 提出的 F 统计量，检验所有回归截距期望值同时为零的原假设。</div></div>
    <div class="concept-item"><div class="term">OP 与 Inv</div><div class="def">营业盈利能力 =（营业收入 − 销售成本 − 销售管理费用 − 利息费用）÷ 账面权益；投资 = 总资产增长率。</div></div>
    <div class="concept-item"><div class="term">HMLO</div><div class="def">正交化价值因子，为 HML 对其他四因子回归的截距与残差之和，均值接近零、方差约为 HML 的一半。</div></div>
  </div>
 '''),
 ('topics', '🔍 专题内容', r'''
  <div class="sec-title">一、五个共同风险因子</div>
  <div class="formula-box"><div class="formula-name">债券市场因子</div><div class="formula-body">TERM = LTG − RF
DEF = CB − LTG</div><div class="formula-note">LTG 为月度长期政府债券收益，RF 为上月末一个月国库券利率，CB 为长期公司债市场组合收益。</div></div>
  <div class="card"><p>三个股票市场因子：整体市场因子、与规模相关的因子、与账面市值比相关的因子。股票收益有由三个股票市场因子带来的共同变异，并通过两个期限结构因子的共同变异与债券收益相联系；除低等级公司债外，只有两个期限结构因子在政府与公司债收益中产生共同变异。</p></div>
  <div class="sec-title">二、三因素模型的因子构造</div>
  <div class="card"><p>每年 6 月把 NYSE 股票按规模中位数分成小（S）、大（B）两组，再按 BE/ME 的 30% 与 70% 分位点分成低（L）、中（M）、高（H）三组；两组规模与三组 BE/ME 的交点构成六个价值加权组合，月度收益从当年 7 月算到次年 6 月。</p></div>
  <div class="formula-box"><div class="formula-name">三因子构造式</div><div class="formula-body">SMB = (S/L + S/M + S/H) ÷ 3 − (B/L + B/M + B/H) ÷ 3
HML = (S/H + B/H) ÷ 2 − (S/L + B/L) ÷ 2
RM − RF = 价值加权市场超额收益</div><div class="formula-note">BE 为账面普通股权益，ME 为市场价值；从 7 月起算以确保上一年账面权益已知，公司须在 COMPUSTAT 出现两年后才纳入以避免存活偏差。</div></div>
  <div class="formula-box"><div class="formula-name">时间序列回归方程族</div><div class="formula-body">单市场因子：R(t) − RF(t) = a + b[RM(t) − RF(t)] + e(t)
三因子：R(t) − RF(t) = a + b[RM(t) − RF(t)] + s·SMB(t) + h·HML(t) + e(t)
五因子：R(t) − RF(t) = a + b[RM(t) − RF(t)] + s·SMB(t) + h·HML(t) + m·TERM(t) + d·DEF(t) + e(t)</div><div class="formula-note">a 为截距，设定良好的资产定价模型应使其与 0 无差别；b、s、h、m、d 为各因子暴露。</div></div>
  <div class="card"><div class="card-title">样本与平均溢价（1963 年 7 月—1991 年 12 月，342 个月）</div>
    <p>RM − RF 平均 0.43%/月（距零仅 1.76 个标准误）；SMB 平均 0.27%/月（t = 1.73），但 25 个股票组合的 SMB 斜率范围超过 1.7，故规模因子造成的预期收益价差约 0.46%/月；HML 平均溢价 0.40%/月（t = 2.91）；TERM 与 DEF 平均分别仅 0.06% 与 0.02%/月，高波动、低均值，能捕捉共同变异但几乎不解释平均收益横截面。</p>
  </div>
  <div class="card"><p>三因子回归的典型 R² 高于 0.93；股票市场 β 全部距零超过 38 个标准误；加入 SMB、HML 使股票 β 向 1.0 收缩。三因子模型使 25 个组合中只有 3 个截距与 0 相差超过 0.2%/月、16 个在 0.1% 以内。</p></div>
  <div class="formula-box"><div class="formula-name">正交化市场因子回归</div><div class="formula-body">RM − RF = 0.50 + 0.44·SMB − 0.63·HML + 0.81·TERM + 0.79·DEF + e
             (2.55)  (6.48)   (−8.23)    (9.09)   (4.62)        R² = 0.38</div><div class="formula-note">RMO 为该回归截距与残差之和，是与四个解释变量不相关的零投资组合收益；市场收益是共同因子的大杂烩。</div></div>
  <div class="card"><p>GRS 检验的五组回归 F 统计量依次为 2.09、1.91、1.75、1.56、1.66；自助法 F 分布概率水平依次为 0.998、0.996、0.985、0.951、0.971。三个股票市场因子产生表现最好的截距，但「七个债券与 25 个股票组合所有截距为 0」的联合检验仍在约 0.95 水平被拒绝；拒绝主要来自最低 BE/ME 五分位股票缺乏规模效应。</p></div>
  <div class="sec-title">三、五因子模型的估值依据</div>
  <div class="formula-box"><div class="formula-name">股利折现模型与账面市值比分解</div><div class="formula-body">m_t = Σ E(d_t+τ) ÷ (1 + r)^τ
M_t ÷ B_t = [Σ E(Y_t+τ − dB_t+τ) ÷ (1 + r)^τ] ÷ B_t</div><div class="formula-note">m_t 为每股价格，E(d_t+τ) 为预期每股股利，r 为长期平均预期股票收益率；M_t 为总市值，Y 为总股权收益，dB 为账面权益变动。</div></div>
  <div class="card"><p>该分解给出三个陈述：固定其他条件，市值越低（账面市值比越高），预期收益率越高；预期盈利越高，预期收益率越高；账面权益的预期增长（投资）越高，预期收益率越低。</p></div>
  <div class="formula-box"><div class="formula-name">五因子模型方程</div><div class="formula-body">Rit − RFt = ai + bi(RMt − RFt) + si·SMBt + hi·HMLt + ri·RMWt + ci·CMAt + eit
三因素基准：Rit − RFt = ai + bi(RMt − RFt) + si·SMBt + hi·HMLt + eit</div><div class="formula-note">若五个暴露捕捉全部预期收益变异，则对所有证券与组合有 ai = 0。</div></div>
  <div class="formula-box"><div class="formula-name">2×3 排序的因子构造</div><div class="formula-body">SMB = (SMB_B/M + SMB_OP + SMB_Inv) ÷ 3
HML = (SH + BH) ÷ 2 − (SL + BL) ÷ 2
RMW = (SR + BR) ÷ 2 − (SW + BW) ÷ 2
CMA = (SC + BC) ÷ 2 − (SA + BA) ÷ 2</div><div class="formula-note">第一字符 S/B 表示规模小/大；第二字符为 B/M 组 H/N/L、OP 组 R/N/W、Inv 组 C/N/A；规模用 NYSE 中位数分 2 组，其余变量用 NYSE 第 30 与 70 百分位分 3 组。</div></div>
  <div class="card"><div class="card-title">样本与描述统计（1963 年 7 月—2013 年 12 月，606 个月）</div>
    <p>样本为 CRSP 与 Compustat 上全部 NYSE、AMEX、NASDAQ 股票，share codes 10 或 11；组合每年 6 月末重构；超额收益为月度收益减一个月美国国债利率。2×3 构造下 RMRF、SMB、HML、RMW、CMA 的月度均值分别为 0.50%、0.29%、0.37%、0.25%、0.33%，t 值分别为 2.74、2.31、3.20、2.92、4.07。</p>
  </div>
  <div class="card"><p>25 个 Size-B/M 组合中，微盘组合平均超额收益从最低 B/M 的 0.26%/月升到最高 B/M 的 1.15%/月，巨盘股仅从 0.46% 升到 0.62%；每个规模五分位中最高 Inv 组合平均收益远低于最低 Inv 组合，微盘高投资组合 0.35%/月是全矩阵最低。</p></div>
  <div class="card"><div class="card-title">GRS 统计量与平均绝对截距（2×3 因子，三因子对五因子）</div>
  <table><tr><th>LHS 组合</th><th>三因子 GRS</th><th>五因子 GRS</th><th>三因子 A|a|</th><th>五因子 A|a|</th></tr>
    <tr><td>25 Size-B/M</td><td>3.62</td><td>2.84</td><td>0.102</td><td>0.094</td></tr>
    <tr><td>25 Size-OP</td><td>2.31</td><td>1.87</td><td>0.108</td><td>0.073</td></tr>
    <tr><td>25 Size-Inv</td><td>4.56</td><td>3.32</td><td>0.112</td><td>0.085</td></tr>
    <tr><td>32 Size-B/M-OP</td><td>2.50</td><td>2.02</td><td>0.152</td><td>0.134</td></tr>
    <tr><td>32 Size-B/M-Inv</td><td>2.72</td><td>1.73</td><td>0.129</td><td>0.091</td></tr>
    <tr><td>32 Size-OP-Inv</td><td>4.38</td><td>2.92</td><td>0.182</td><td>0.103</td></tr>
  </table>
  <p>对六组 LHS 组合，五因子模型的 GRS 统计量与平均绝对截距都更小；改善最大的是 32 个 Size-OP-Inv 组合，达 6.9~8.2 个基点/月。五因子模型解释了所考察组合横截面预期收益方差的 71%~94%，但 GRS 检验仍轻易拒绝所有模型。</p></div>
  <div class="sec-title">四、HML 冗余与模型选择</div>
  <div class="card"><p>把 HML 对其他四因子回归，2×3 因子下截距仅 0.04%（t = 0.47），与零无差别；CMA 斜率 1.04（t = 23.03）、RMW 斜率 0.23（t = 5.36）说明 HML 的平均收益主要被投资与盈利因子暴露捕捉。因此在 1963—2013 年美国数据中，HML 对描述平均收益是冗余的。</p>
    <p>只关心异常收益时，剔除 HML 的四因子模型表现与五因子模型一样好；若还关心组合对规模、价值、盈利、投资溢价的倾斜，应选五因子模型。六组 LHS 组合中有四组，对 RMW 与 CMA 负暴露的小股票组合是最大的资产定价问题，典型为「低盈利却大量投资的小公司」。</p></div>
  <div class="sec-title">五、模型应用</div>
  <div class="card"><ul class="styled">
    <li>选择组合：用历史超额收益对因子回归估计暴露，再用因子历史平均溢价估计组合无条件预期收益。</li>
    <li>评价组合表现：管理组合超额收益对因子回归的截距即平均异常收益，判断经理能否跑赢被动组合。</li>
    <li>事件研究：三因子模型中 HML 载荷低会降低收购公司的平均股票收益，产生持续的负异常收益。</li>
    <li>估计资本成本：可用因子暴露与溢价估计公司证券预期收益，但个股参数估计的抽样误差会很严重。</li>
  </ul></div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="sec-title">重点问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么期限结构因子能捕捉大量共同变异，却几乎不解释平均收益横截面？</div><div class="qa-a"><span class="ans-tag">参考答案</span>TERM 与 DEF 波动性与 SMB、HML 相当，因此能捕捉股票与债券收益的大量共同变异；但它们平均风险溢价仅 0.06% 与 0.02%/月，几乎为零，因此无法解释平均收益在横截面上的差异。解释强横截面变异的任务落在市场、规模与价值因子上。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">SMB 与 HML 的斜率分别和什么特征系统相关？</div><div class="qa-a"><span class="ans-tag">参考答案</span>SMB 斜率与规模相关，每个 BE/ME 五分位中从较小规模到较大规模单调递减；HML 斜率与 BE/ME 系统相关，每个规模五分位中从最低 BE/ME 的强负值到最高 BE/ME 的强正值单调递增。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">股利折现模型为什么能引出盈利与投资两个因子？</div><div class="qa-a"><span class="ans-tag">参考答案</span>把公司市值写成未来股权收益减账面权益变动的贴现和，再除以当期账面权益，可得：固定其他条件时账面市值比越高、预期盈利越高，预期收益率越高；账面权益的预期增长（投资）越高，预期收益率越低。因此盈利与投资是预期收益横截面的自然变量。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么说 HML 在五因子模型中是冗余因子？</div><div class="qa-a"><span class="ans-tag">参考答案</span>把 HML 对其他四因子回归，截距与零无差别（0.04%，t = 0.47），其平均收益被对 RMW 与 CMA 的暴露完全捕捉；因此加入 HML 不改善由无风险资产、市场组合、SMB、RMW、CMA 构成的均值—方差有效切点组合。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">GRS 检验拒绝了五因子模型，为什么仍说模型表现良好？</div><div class="qa-a"><span class="ans-tag">参考答案</span>拒绝关注的是所有截距是否严格为零；因因子吸收了收益的大部分变异（平均 R² 0.91~0.93），即使很小的异常平均收益也会统计显著。五因子模型解释了所考察组合横截面预期收益方差的 71%~94%，单个组合未解释平均收益大多接近零，相对表现仍优于三因子模型。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">练习题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>写出 TERM 与 DEF 的定义，并说明各代理什么风险。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>TERM = LTG − RF，长期政府债收益减一个月国库券利率，代理期限风险；DEF = CB − LTG，长期公司债组合收益减长期政府债收益，代理违约风险。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>2×3 排序中 SMB、HML 的组合构造式分别是什么？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>SMB = (S/L + S/M + S/H) ÷ 3 − (B/L + B/M + B/H) ÷ 3；HML = (S/H + B/H) ÷ 2 − (S/L + B/L) ÷ 2。前者控制 BE/ME 后比较规模，后者控制规模后比较 BE/ME。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>RMW 与 CMA 分别由哪两类组合收益相减得到？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>RMW = 盈利稳健组合 − 盈利疲弱组合；CMA = 低投资（保守）组合 − 高投资（激进）组合，均对小、大股票组合等权。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>三因子模型样本期与五因子模型样本期分别是多少个月？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>三因子模型为 1963 年 7 月—1991 年 12 月，342 个月；五因子模型为 1963 年 7 月—2013 年 12 月，606 个月。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>25 个 Size-B/M 组合中，微盘股从最低 B/M 到最高 B/M 的平均超额收益如何变化？巨盘股呢？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>微盘从 0.26%/月升到 1.15%/月，巨盘从 0.46%/月升到 0.62%/月。价值效应在小股票中更强。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>为什么低盈利却大量投资的小公司组合是五因子模型最大的难题？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>这类组合的五因子截距非常负，例如 32 个 Size-OP-Inv 组合中最低盈利且最高投资的小股票组合截距 0.47%/月（t = 5.89），足以拒绝模型；而同类大股票组合却产生小的正截距，使行为解释面临挑战。</div></div>
 '''),
 ('key', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="card"><ul class="styled">
    <li>五个共同风险因子与股票、债券收益的联系。</li>
    <li>SMB、HML、RMW、CMA 的构造式与排序规则。</li>
    <li>三因子与五因子回归方程、零截距含义。</li>
    <li>GRS 检验、HML 冗余、低盈利高投资小股票问题。</li>
  </ul></div>
  <div class="sec-title">易错辨析</div>
  <div class="alert alert-red"><strong>低平均溢价不等于因子无关。</strong>TERM 与 DEF 能捕捉大量共同变异，只是不解释平均收益横截面。</div>
  <div class="alert alert-gold"><strong>HML 冗余不等于价值效应不存在。</strong>它的平均收益被盈利与投资因子暴露吸收，是因子间的统计关系。</div>
  <div class="alert alert-blue"><strong>GRS 拒绝是绝对标准，模型比较看相对表现。</strong>五因子在所有指标上优于三因子，但仍被拒绝。</div>
 '''),
 ],
},
{
 'id': 13, 'file': 'unit/REFERENCE.html', 'icon': '★', 'group': '速查',
 'title': '名词·公式·模型速查', 'tag': 'Reference',
 'subtitle': '核心公式 · 模型对比 · 关键数字 · 易错辨析',
 'source': 'REFERENCE',
 'desc': '全课程核心公式、模型对比、关键数字与易错点一页速查',
 'tabs': [
 ('overview', '📋 公式速查', r'''
  <div class="sec-title">收益、风险与配置</div>
  <table><tr><th>名称</th><th>公式</th><th>关键变量</th></tr>
    <tr><td>持有期收益率</td><td>(期末价格 − 期初价格 + 现金收入) ÷ 期初价格</td><td>现金收入含股利、利息</td></tr>
    <tr><td>均值—方差效用</td><td>U = E(r) − 0.5Aσ²</td><td>A 为风险厌恶系数</td></tr>
    <tr><td>完整组合收益</td><td>E(r_C) = r_f + y[E(r_P) − r_f]</td><td>y 为风险组合权重</td></tr>
    <tr><td>完整组合风险</td><td>σ_C = yσ_P</td><td>无风险资产标准差为 0</td></tr>
    <tr><td>最优配置比例</td><td>y* = [E(r_P) − r_f] ÷ (Aσ_P²)</td><td>分母是方差不是标准差</td></tr>
    <tr><td>夏普比率</td><td>S_P = [E(r_P) − r_f] ÷ σ_P</td><td>CAL 斜率</td></tr>
    <tr><td>两资产组合方差</td><td>σ_P² = w₁²σ₁² + w₂²σ₂² + 2w₁w₂ρσ₁σ₂</td><td>ρ 为相关系数</td></tr>
  </table>
  <div class="sec-title">资产定价</div>
  <table><tr><th>名称</th><th>公式</th><th>关键变量</th></tr>
    <tr><td>单指数模型</td><td>R_i = α_i + β_i R_m + e_i</td><td>R 为超额收益</td></tr>
    <tr><td>风险分解</td><td>σ²_i = β²_i σ²_m + σ²(e_i)</td><td>系统 + 非系统</td></tr>
    <tr><td>协方差</td><td>Cov(R_i, R_j) = β_i β_j σ²_m</td><td>残差互不相关</td></tr>
    <tr><td>β 系数</td><td>β_i = Cov(r_i, r_M) ÷ σ²_M = ρσ_i ÷ σ_M</td><td>组合 β 为加权平均</td></tr>
    <tr><td>证券市场线</td><td>E(r_i) = r_f + β_i[E(r_M) − r_f]</td><td>CAPM 核心方程</td></tr>
    <tr><td>α 系数</td><td>α_i = E(r_实) − E(r_正)</td><td>正为低估、负为高估</td></tr>
    <tr><td>多因素 SML</td><td>E(r_i) = r_f + Σ β_ij RP_j</td><td>RP_j 为因子风险溢价</td></tr>
    <tr><td>单因素 APT</td><td>E(R_P) = β_P × RP_F</td><td>仅对充分分散化组合</td></tr>
    <tr><td>信息比率</td><td>IR = α_A ÷ σ(e_A)，S_H² = S_m² + IR²</td><td>积极组合贡献</td></tr>
    <tr><td>Fama-French 三因素</td><td>r_it = α_i + β_iM R_Mt + β_iSMB SMB_t + β_iHML HML_t + e_it</td><td>规模、价值因子</td></tr>
    <tr><td>五因子模型</td><td>Rit − RFt = ai + bi(RMt − RFt) + si·SMBt + hi·HMLt + ri·RMWt + ci·CMAt + eit</td><td>盈利、投资因子</td></tr>
  </table>
  <div class="sec-title">工具、交易与财报</div>
  <table><tr><th>名称</th><th>公式</th><th>关键变量</th></tr>
    <tr><td>应税等价收益率</td><td>免税收益率 ÷ (1 − 边际税率)</td><td>比较免税与应税债券</td></tr>
    <tr><td>价格加权指数</td><td>Σ p_i ÷ 除数</td><td>拆股需调低除数</td></tr>
    <tr><td>市值加权指数</td><td>Σ Q_t p_t ÷ Σ Q_0 p_0 × I_0</td><td>不受拆股影响</td></tr>
    <tr><td>看涨期权到期收益</td><td>max(S_T − X, 0)，净利润再减 C</td><td>X 为行权价</td></tr>
    <tr><td>期货多头利润</td><td>S_T − F_0</td><td>F_0 为初始期货价</td></tr>
    <tr><td>保证金比例</td><td>(N×P − 借款) ÷ (N×P)</td><td>低于维持保证金触发追缴</td></tr>
    <tr><td>基金净值</td><td>(基金资产 − 基金负债) ÷ 份额总数</td><td>NAV</td></tr>
    <tr><td>基金总回报</td><td>(期末 NAV − 期初 NAV + 分配) ÷ 期初 NAV</td><td>分配不可遗漏</td></tr>
    <tr><td>跨境投资收益</td><td>(1 + r_本币)(1 + r_汇率) − 1</td><td>汇率可吞掉本币收益</td></tr>
    <tr><td>永续估值</td><td>P = D ÷ r</td><td>r 上升价格下降</td></tr>
    <tr><td>经营杠杆</td><td>DOL = 边际贡献 ÷ EBIT</td><td>EBIT 接近 0 时趋向无穷</td></tr>
    <tr><td>杜邦分解</td><td>ROE = 净利率 × 资产周转率 × 权益乘数</td><td>分辨盈利、效率、杠杆</td></tr>
    <tr><td>经济增加值</td><td>EVA = NOPAT − WACC × 投入资本</td><td>ROIC 高于 WACC 才创造价值</td></tr>
  </table>
 '''),
 ('concepts', '📖 名词速查', r'''
  <div class="sec-title">核心术语</div>
  <table><tr><th>术语</th><th>含义</th><th>易混点</th></tr>
    <tr><td>实物资产 / 金融资产</td><td>直接形成生产能力 / 对未来现金流的索取权</td><td>金融资产不直接创造社会财富</td></tr>
    <tr><td>一级市场 / 二级市场</td><td>发行人融资 / 投资者之间转手</td><td>二级市场成交款不流向发行人</td></tr>
    <tr><td>系统风险 / 非系统风险</td><td>不可分散 / 可分散</td><td>只有系统风险获得补偿</td></tr>
    <tr><td>CAL / CML / SML</td><td>任意风险组合 / 市场组合 / 任意证券</td><td>CML 横轴 σ，SML 横轴 β</td></tr>
    <tr><td>最小方差组合 / 切点组合</td><td>风险最小 / 夏普比率最大</td><td>加入无风险资产后最优点改变</td></tr>
    <tr><td>SCL / SML</td><td>时间序列回归线 / 均衡定价线</td><td>截距分别为 α 与 r_f</td></tr>
    <tr><td>APT / CAPM</td><td>无套利 / 市场均衡</td><td>APT 不保证个股落在 SML 上</td></tr>
    <tr><td>开放式 / 封闭式基金</td><td>份额可变、按净值申赎 / 份额固定、二级市场交易</td><td>后者市价可偏离净值</td></tr>
    <tr><td>会计盈余 / 经济盈余</td><td>账面利润 / 可持续真实盈利</td><td>研发支出费用化会低估成长公司</td></tr>
    <tr><td>需求冲击 / 供给冲击</td><td>产出与物价同向 / 产出降物价升</td><td>供给冲击下政策左右为难</td></tr>
    <tr><td>弱式 / 半强式 / 强式有效</td><td>历史交易信息 / 全部公开信息 / 加内幕信息</td><td>信息集层层包含</td></tr>
    <tr><td>SMB / HML / RMW / CMA</td><td>规模 / 价值 / 盈利 / 投资因子</td><td>均为多空组合收益之差</td></tr>
  </table>
  <div class="sec-title">判定规则速记</div>
  <div class="card"><ul class="styled">
    <li>α &gt; 0 低估买入，α &lt; 0 高估剔除，α = 0 均衡定价。</li>
    <li>项目 IRR &gt; CAPM 要求收益率才投资。</li>
    <li>保证金比例低于维持要求时触发追加保证金通知。</li>
    <li>ROIC &gt; WACC 时 EVA 为正，企业创造价值。</li>
    <li>公告后仍有累计超额收益构成对半强式有效的拒绝。</li>
    <li>套利三条件：零投资、无因素风险、正利润，缺一不可。</li>
  </ul></div>
 '''),
 ('topics', '🔍 模型对比', r'''
  <div class="sec-title">四条定价主线对比</div>
  <table><tr><th>模型</th><th>风险度量</th><th>推出机制</th><th>适用对象</th><th>核心结论</th></tr>
    <tr><td>CAPM</td><td>市场 β</td><td>市场均衡 + 均值—方差有效</td><td>所有资产</td><td>E(r) = r_f + β[E(r_M) − r_f]</td></tr>
    <tr><td>单指数模型</td><td>市场 β + 残差</td><td>统计回归</td><td>任意状态</td><td>可含非零 α，总风险分两项</td></tr>
    <tr><td>APT</td><td>多个因子 β</td><td>无套利</td><td>充分分散化组合</td><td>E(R) = Σ β_j RP_j</td></tr>
    <tr><td>Fama-French 多因子</td><td>规模、价值、盈利、投资</td><td>实证因子构造</td><td>股票组合横截面</td><td>五因子解释 71%~94% 方差</td></tr>
  </table>
  <div class="sec-title">CML 与 SML</div>
  <table><tr><th>比较项</th><th>CML</th><th>SML</th></tr>
    <tr><td>横轴</td><td>σ（总风险）</td><td>β（系统风险）</td></tr>
    <tr><td>对象</td><td>有效组合</td><td>任意证券与组合</td></tr>
    <tr><td>斜率</td><td>[E(r_M) − r_f] ÷ σ_M</td><td>E(r_M) − r_f</td></tr>
  </table>
  <div class="sec-title">三种有效形式与市场异象</div>
  <table><tr><th>形式</th><th>信息集</th><th>典型反例</th></tr>
    <tr><td>弱式</td><td>历史价量</td><td>动量、反转、一月效应</td></tr>
    <tr><td>半强式</td><td>全部公开信息</td><td>规模效应、价值效应、盈余公告后漂移</td></tr>
    <tr><td>强式</td><td>公开 + 内幕信息</td><td>内部人交易超额收益</td></tr>
  </table>
  <div class="sec-title">关键数字</div>
  <table><tr><th>数字</th><th>含义</th></tr>
    <tr><td>3n + 2 与 n(n+3)/2</td><td>单指数模型与全协方差模型所需估计量；n = 50 时为 152 与 1325</td></tr>
    <tr><td>0.5239</td><td>HP 证券特征线回归的 R²，市场指数解释约 52% 的 HP 收益方差</td></tr>
    <tr><td>18.4%</td><td>r_f = 8%、E(r_M) = 16%、β = 1.3 时项目的 CAPM 要求收益率</td></tr>
    <tr><td>13.3%</td><td>东北航空双因素模型算例的预期收益率与多因素 SML 结果</td></tr>
    <tr><td>58.33 美元 / 115.38 美元</td><td>融资买入与卖空算例的追缴保证金触发价</td></tr>
    <tr><td>12.07 元</td><td>12 元买入 A 股 10000 股、计双边费用后的保本卖出价</td></tr>
    <tr><td>0.43% / 0.27% / 0.40%</td><td>三因子模型 RM − RF、SMB、HML 的月度平均溢价</td></tr>
    <tr><td>0.50% / 0.29% / 0.37% / 0.25% / 0.33%</td><td>五因子模型 2×3 构造下 RMRF、SMB、HML、RMW、CMA 的月度均值</td></tr>
    <tr><td>342 / 606 个月</td><td>三因子模型与五因子模型的样本月数</td></tr>
    <tr><td>8.5 个百分点</td><td>流动性最差股票相对流动性最好股票的年化平均收益差</td></tr>
  </table>
 '''),
 ('qa', '❓ 自测问答', r'''
  <div class="sec-title">自测问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">从马科维茨全协方差模型到单指数模型、CAPM、APT，各自解决什么问题？</div><div class="qa-a"><span class="ans-tag">参考答案</span>单指数模型用共同因素减少估计量；CAPM 在均衡假设下给出风险与期望收益的定价关系；APT 不依赖市场组合，仅用无套利就得到期望收益与因子 β 的关系，并可扩展到多因素。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">α 在指数模型与 CAPM 中的含义是否相同？</div><div class="qa-a"><span class="ans-tag">参考答案</span>相关但侧重不同。指数模型中 α 是回归截距，代表市场超额收益为零时的期望收益与企业私有信息带来的增量风险溢价；CAPM 中 α 是实际期望收益与 SML 正常收益之差，用于判断低估或高估。均衡时两者都应为 0。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">分散化、系统风险、β、SML 四者如何串成一条逻辑链？</div><div class="qa-a"><span class="ans-tag">参考答案</span>分散化消除非系统风险，只剩系统风险；单只证券的系统风险由它对市场组合的协方差即 β 度量；均衡时只有系统风险获得补偿，于是期望收益与 β 呈线性关系，形成证券市场线。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么「好公司」不等于「好股票」可以贯穿多个章节？</div><div class="qa-a"><span class="ans-tag">参考答案</span>投资回报取决于价格相对未来现金流和风险是否合理：宏观与贴现率决定估值倍数，行业结构决定盈利弹性，财报分析判断利润质量，有效市场观点提示价格可能已经反映信息。公司质量只是其中一环。</div></div>
 '''),
 ('practice', '✏️ 综合练习', r'''
  <div class="sec-title">综合练习</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>r_f = 4%、E(r_M) = 10%、某股票 β = 1.2，分析师预测收益 12%。求正常收益、α 与操作建议。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>正常收益 = 4% + 1.2 × 6% = 11.2%；α = 12% − 11.2% = 0.8% &gt; 0，价格被低估，应买入。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>某组合 β = 0.8、σ = 18%、E(r) = 9%，r_f = 3%。夏普比率是多少？若市场组合 E(r_M) = 10.5%、σ_M = 15%，市场夏普比率是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>组合 S = (9% − 3%) ÷ 18% = 0.333；市场 S_m = (10.5% − 3%) ÷ 15% = 0.5。组合夏普比率低于市场组合。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>两资产 σ₁ = 20%、σ₂ = 12%、w₁ = w₂ = 0.5，ρ = −1 时的组合标准差是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>σ_P = |0.5 × 20% − 0.5 × 12%| = 4%。完全负相关时组合方差为 (w₁σ₁ − w₂σ₂)²；若按 σ₂ ÷ (σ₁ + σ₂) 设权重可降至 0。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>某基金期初 NAV 2.00 元、期末 2.10 元、期间每份分配 0.08 元，总回报是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>(2.10 − 2.00 + 0.08) ÷ 2.00 = 9%。分配必须计入，否则只有 5%。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>列出从组合构建到绩效评价的完整链条中，各章模型分别用在哪一步。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>投资过程与资产配置确定大类比例；均值—方差效用与 CAL 确定风险资产与无风险资产比例；组合方差与有效边界确定最优风险组合；指数模型与信息比率用于主动组合权重；CAPM、APT 与多因子模型给出要求收益率与业绩评价基准；宏观行业财报分析用于证券选择；有效市场与行为金融解释定价偏差与策略边界。</div></div>
 '''),
 ('key', '⭐ 考前复盘', r'''
  <div class="sec-title">六条主线</div>
  <div class="card"><ol class="styled">
    <li>投资是跨期选择，收益与风险必须同时度量。</li>
    <li>金融市场与工具决定可交易的风险收益结构。</li>
    <li>组合风险来自协方差，分散化只消除非系统风险。</li>
    <li>均衡下只有系统风险被定价，形成 SML 与 α 判定。</li>
    <li>无套利与多因素模型放松假设、解释更多横截面差异。</li>
    <li>有效市场与行为金融讨论价格是否、何时反映信息。</li>
  </ol></div>
  <div class="sec-title">五个最易失分点</div>
  <div class="alert alert-red"><strong>区分 payoff 与 profit、σ 与 σ²、CAL 与 CML、SCL 与 SML、β 与 σ。</strong>这五组概念在计算题中反复出现。</div>
  <div class="alert alert-gold"><strong>公式条件要写清楚。</strong>y* 分母是 Aσ²，β 用协方差除以市场方差，多因素 SML 的因子 F 是意外波动。</div>
  <div class="alert alert-blue"><strong>判定题先给结论再给理由。</strong>低估/高估、是否投资、是否触发追缴、是否拒绝有效形式，都要先明确回答。</div>
 '''),
 ],
},
]
