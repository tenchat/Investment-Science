# -*- coding: utf-8 -*-
"""投资学 · 单元 1-4：市场与工具"""

UNITS = [
{
 'id': 1, 'file': 'unit/1.html', 'icon': '1', 'group': '市场与工具',
 'title': '投资学导论', 'tag': 'Chapter 1',
 'subtitle': '投资的定义 · 实物与金融资产 · 金融市场功能 · 投资过程 · 分析思路',
 'source': '1 投资学.pdf',
 'desc': '投资的跨期含义、资产形态、市场功能、投资决策流程与两种分析路径',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本章知识框架</div>
  <div class="mindmap"><div class="mindmap-center">投资学导论</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、投资是什么</div><ul class="branch-body">
        <li>牺牲当前消费，换取未来不确定的回报</li>
        <li>收益、风险、期限、约束必须同时比较</li>
        <li>投资不同于储蓄，也不同于投机</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、资产形态</div><ul class="branch-body">
        <li>实物资产：土地、设备、知识产权</li>
        <li>金融资产：对未来现金流的索取权</li>
        <li>固定收益、权益、衍生证券三大类</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、金融市场</div><ul class="branch-body">
        <li>价格发现与信息传递</li>
        <li>连接储蓄与融资、提供流动性</li>
        <li>安排消费时点、分配与转移风险</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、投资过程</div><ul class="branch-body">
        <li>明确目标与约束 → 资产配置</li>
        <li>证券分析与选择 → 交易执行</li>
        <li>监测组合 → 绩效评估</li>
        <li>自上而下 / 自下而上</li>
      </ul></div>
    </div>
  </div>
  <div class="sec-title">投资决策的逻辑链</div>
  <div class="flow"><span>当前可支配资源</span><i>→</i><span>延后消费</span><i>→</i><span>配置到资产</span><i>→</i><span>未来不确定回报</span><i>→</i><span>承担风险</span></div>
  <div class="lead">投资把当前可支配资源转化为未来收益的可能性，意味着延后部分消费。未来结果存在不确定性，因此投资决策必须同时比较预期回报、风险、期限和个人约束。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">核心概念卡片</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">投资</div><div class="def">牺牲当前可用资金或消费，把资源配置到资产上，以期<em>在未来获得回报</em>；回报不是保证值，必须与承担的不确定性一起评价。</div></div>
    <div class="concept-item"><div class="term">实物资产</div><div class="def">土地、设备、知识产权等能够直接生产商品或服务的资产，直接形成社会的生产和消费能力。</div></div>
    <div class="concept-item"><div class="term">金融资产</div><div class="def">对未来现金流或其他资产的<em>契约性索取权</em>，是财富的权利凭证，本身通常不直接提供生产能力。</div></div>
    <div class="concept-item"><div class="term">资产配置</div><div class="def">在股票、债券、现金等大类资产之间决定组合比例，决定组合收益与风险的大框架。</div></div>
    <div class="concept-item"><div class="term">金融中介</div><div class="def">在资金供需双方之间提供融资、投资、托管或交易服务的机构，包括银行、基金、投资银行。</div></div>
    <div class="concept-item"><div class="term">风险溢价</div><div class="def">风险资产的预期收益率超过无风险利率的部分，是对承担不确定性的补偿。</div></div>
    <div class="concept-item"><div class="term">自上而下分析</div><div class="def">从宏观经济与行业环境入手，逐层向下选择具体证券。</div></div>
    <div class="concept-item"><div class="term">自下而上分析</div><div class="def">从公司与证券的基本面入手，再判断其在组合中的位置。</div></div>
  </div>
  <div class="sec-title">金融资产如何联系实体经济</div>
  <div class="card"><ol class="styled">
    <li>储蓄者提供资金，经由银行、基金或证券市场配置给融资者。</li>
    <li>融资者将资金用于设备、研发、营运等实物投资。</li>
    <li>未来产生的现金流支持利息、分红或本金偿付。</li>
    <li>金融权利的价值最终依赖底层经济活动与履约能力。</li>
  </ol></div>
 '''),
 ('topics', '🔍 专题内容', r'''
  <div class="sec-title">一、金融市场的功能</div>
  <div class="keypoint"><div class="keypoint-num">1</div><div class="keypoint-body"><strong>信息功能</strong>：市场形成价格并传递信息，把分散的经济信息汇总到资产价格中。</div></div>
  <div class="keypoint"><div class="keypoint-num blue">2</div><div class="keypoint-body"><strong>资本配置</strong>：连接资金供需，把储蓄导向能够运用资金的融资者。</div></div>
  <div class="keypoint"><div class="keypoint-num gold">3</div><div class="keypoint-body"><strong>消费时点安排</strong>：提供流动性，让投资者在不同时期之间转移购买力。</div></div>
  <div class="keypoint"><div class="keypoint-num green">4</div><div class="keypoint-body"><strong>风险配置</strong>：通过资产组合与衍生工具分配风险；市场并不消除风险，而是改变风险由谁承担、如何定价。</div></div>
  <div class="sec-title">二、投资决策过程</div>
  <div class="steps">
    <div class="step">明确投资目标、期限、流动性需求、税收状况与风险承受等约束。</div>
    <div class="step">在大类资产之间做出<strong>资产配置</strong>决策，确定股票、债券、现金等的比例。</div>
    <div class="step">进行证券分析与选择，在每一类资产内部挑选具体品种。</div>
    <div class="step">执行交易，控制交易成本与市场冲击。</div>
    <div class="step">持续监测组合，结合目标变化与市场变化再平衡，并评估绩效。</div>
  </div>
  <div class="sec-title">三、两类分析路径</div>
  <table><tr><th>比较项</th><th>自上而下</th><th>自下而上</th></tr>
    <tr><td>起点</td><td>宏观经济与行业环境</td><td>公司或证券的基本面</td></tr>
    <tr><td>路径</td><td>宏观 → 行业 → 公司 → 证券</td><td>公司 → 证券 → 组合位置</td></tr>
    <tr><td>关键判断</td><td>周期位置、政策方向、行业景气</td><td>盈利、现金流、估值与价格</td></tr>
    <tr><td>共同要求</td><td colspan="2">最终都要把价格、风险与投资目标联系起来</td></tr>
  </table>
  <div class="sec-title">四、市场参与者与风险传导</div>
  <div class="card"><p>企业、家庭、银行、基金和投资银行分别承担融资、储蓄、投资管理与证券发行交易等角色。证券化和杠杆会改变风险的持有者，也可能把局部风险传导到系统层面。</p></div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="sec-title">重点问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">投资与储蓄、当前消费之间是什么关系？</div><div class="qa-a"><span class="ans-tag">参考答案</span>投资把当前可支配资源转化为未来收益的可能性，意味着延后部分消费。未来结果存在不确定性，因此投资决策必须同时比较预期回报、风险、期限和个人约束。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">金融资产本身是否直接创造社会财富？它与实物资产如何联系？</div><div class="qa-a"><span class="ans-tag">参考答案</span>金融资产通常是对现金流或资产的索取权，不像设备、土地和知识产权那样直接提供生产能力。它把资金从储蓄者引向融资者；融资者据此购置实物资产、开展生产，金融权利的价值最终依赖底层经济活动和履约能力。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">金融市场对投资者和融资者有哪些作用？</div><div class="qa-a"><span class="ans-tag">参考答案</span>市场形成价格并传递信息，连接资金供需、提供流动性，让投资者安排消费时点，并通过资产组合和衍生工具分配风险。市场并不消除风险，而是改变风险由谁承担、如何定价。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">自上而下和自下而上的分析有何不同？</div><div class="qa-a"><span class="ans-tag">参考答案</span>自上而下先看宏观环境，再看行业、公司和证券；自下而上先研究公司或证券，再判断其在组合中的位置。两者是互补的分析入口，最终都要回到价格、风险和投资目标。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么说资产配置比挑选个股更决定组合结果？</div><div class="qa-a"><span class="ans-tag">参考答案</span>资产配置决定组合暴露在哪些大类风险上，是收益与风险的大框架；个别证券的选择只在大框架内产生边际影响。实证中股票与债券之间、行业之间的分配对组合收益的解释力大于个股挑选。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">练习题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>下列哪项最能概括投资的经济含义？<br>A. 保证未来获得固定收益　B. 牺牲当前资源以换取未来不确定回报　C. 只购买能够交易的金融产品　D. 把风险完全转移给金融市场</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>B。投资涉及跨期资源配置，未来回报具有不确定性；交易市场可以分配风险，但不能将风险完全消除。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>请用「储蓄者—金融市场—融资者」说明资金如何流向实体经济。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>储蓄者提供资金，经由银行、基金或证券市场配置给融资者；融资者将资金用于设备、研发、营运等实物投资，未来现金流再支持利息、分红或本金偿付。金融资产是资金配置的权利凭证，最终偿付依赖真实现金流。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>「只要一家公司的基本面好，它的股票就是好投资。」这句话是否成立？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>不一定。投资回报不仅取决于公司质量，还取决于买入价格、未来预期、风险和持有期限。优秀公司若价格已经过高，仍可能带来较低甚至负的投资回报。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>某投资者年初投入 10 万元，年末资产价值 10.8 万元，期间收到现金收入 3000 元。持有期收益率是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>(10.8 − 10 + 0.3) ÷ 10 = 11%。持有期收益同时计入价格变化和现金收入，分母为期初投入。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>金融市场能够分散掉全部风险吗？为什么？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>不能。市场通过组合与衍生工具改变风险的承担者与定价，可以分散公司特有的非系统风险；影响所有资产的共同冲击仍无法消除，投资者承担系统风险才获得相应补偿。</div></div>
 '''),
 ('key', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="card"><ul class="styled">
    <li>投资的三要素：当前牺牲、未来回报、不确定性。</li>
    <li>实物资产与金融资产的区分标准：是否直接形成生产能力。</li>
    <li>金融市场四项功能：信息、资本配置、消费时点、风险配置。</li>
    <li>投资决策五步流程与资产配置在其中的地位。</li>
  </ul></div>
  <div class="sec-title">易错辨析</div>
  <div class="alert alert-red"><strong>「金融市场消除风险」是错的。</strong>市场分配与转移风险，改变由谁承担、如何定价，但系统风险始终存在。</div>
  <div class="alert alert-gold"><strong>「金融资产就是社会财富」是错的。</strong>金融资产是对实物资产所产生现金流的索取权，是社会财富的权利凭证；同一份实物资产可能对应多层金融权利。</div>
  <div class="alert alert-blue"><strong>自上而下与自下而上不是互斥答案。</strong>两者起点不同，可以结合使用；题目问「区别」时抓起点，问「关系」时答互补。</div>
 '''),
 ],
},
{
 'id': 2, 'file': 'unit/2.html', 'icon': '2', 'group': '市场与工具',
 'title': '资产类别与金融工具', 'tag': 'Chapter 2',
 'subtitle': '货币市场 · 债券 · 权益证券 · 股票指数 · 期权与期货',
 'source': '2 资产类别和金融工具.pdf',
 'desc': '各类投资工具的期限、风险与收益结构，指数编制与衍生品到期损益',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本章知识框架</div>
  <div class="mindmap"><div class="mindmap-center">资产类别与金融工具</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、货币市场</div><ul class="branch-body">
        <li>期限一年以内、流动性强</li>
        <li>国库券、大额存单、商业票据</li>
        <li>银行承兑汇票、欧洲美元</li>
        <li>回购、联邦基金、LIBOR</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、债券与权益</div><ul class="branch-body">
        <li>国债、机构债、市政债、公司债</li>
        <li>抵押支持证券与利率风险</li>
        <li>普通股：剩余索取权与有限责任</li>
        <li>优先股：固定股利、优先偿付</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、股票指数</div><ul class="branch-body">
        <li>价格加权与除数调整</li>
        <li>市值加权指数</li>
        <li>等权重指数</li>
        <li>点位不可跨指数直接比较</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、衍生证券</div><ul class="branch-body">
        <li>看涨、看跌期权的权利与义务</li>
        <li>期权到期收益与净利润</li>
        <li>期货多空盈亏</li>
        <li>附权债券：可赎回、可转换</li>
      </ul></div>
    </div>
  </div>
  <div class="lead">比较金融工具时，除预期收益外还要辨别期限、信用风险、利率风险、流动性、税收处理，以及收益与标的资产之间的关系。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">核心概念卡片</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">回购协议（Repo）</div><div class="def">以政府证券作担保的短期融资安排：交易商卖出证券并约定次日以略高价格买回，<em>价差即回购利息</em>，信用风险很低。</div></div>
    <div class="concept-item"><div class="term">欧洲美元</div><div class="def">存放在外国银行或美国银行国外分支机构的以美元计价存款；其大额存单流动性较差、风险较高，因而支付较高利息。</div></div>
    <div class="concept-item"><div class="term">市政债券</div><div class="def">州和地方政府发行的债券，利息收入免联邦税、有时免州与地方税；分一般责任债券与收益债券。</div></div>
    <div class="concept-item"><div class="term">价格加权指数</div><div class="def">以成份股价格之和除以除数计算，等价于「各持一股」的组合；高价股权重更大，拆股需调低除数。</div></div>
    <div class="concept-item"><div class="term">市值加权指数</div><div class="def">按当前总市值与基期总市值之比计算，权重由市场价值决定，<em>不受股票拆分影响</em>。</div></div>
    <div class="concept-item"><div class="term">看涨 / 看跌期权</div><div class="def">看涨期权给予按行权价买入标的的权利，看跌期权给予卖出的权利；买方支付期权费，卖方承担对应义务。</div></div>
    <div class="concept-item"><div class="term">期货</div><div class="def">约定在交割日按期货价格买入或卖出标的资产的合约；多头承诺买入，空头承诺卖出，双方均承担履约义务。</div></div>
    <div class="concept-item"><div class="term">衍生证券</div><div class="def">收益取决于其他资产价格（商品、债券、股票、市场指数）的证券，与收益仅取决于发行人财务状况的原生证券相对。</div></div>
  </div>
  <div class="sec-title">货币市场工具清单</div>
  <table><tr><th>工具</th><th>关键特征</th></tr>
    <tr><td>国库券 T-bills</td><td>初始期限 28、91、182 或 364 天；变现能力最强；利息免州与地方税</td></tr>
    <tr><td>大额定期存单 CDs</td><td>到期一次还本付息；面额超过 100000 美元通常可转让；短期 CDs 变现能力很强</td></tr>
    <tr><td>商业票据</td><td>大型企业发行的短期无担保债务凭证；通常 1 至 2 个月，最长 270 天</td></tr>
    <tr><td>银行承兑汇票</td><td>客户向银行发出的未来付款指令，通常 6 个月以内；以银行信用替代客户信用</td></tr>
    <tr><td>欧洲美元</td><td>境外以美元计价存款，多为 6 个月以下定期存款</td></tr>
    <tr><td>回购与逆回购</td><td>以政府证券作抵押的隔夜或定期融资，中央银行借此进行公开市场操作</td></tr>
    <tr><td>联邦基金</td><td>银行在联邦储备银行储备账户资金的隔夜拆借，利率为联邦基金利率</td></tr>
    <tr><td>经纪人拆借</td><td>经纪人向银行借入资金支付购买股票，银行要求时立即归还；利率通常比短期国库券高约 1%</td></tr>
    <tr><td>LIBOR</td><td>伦敦大型银行之间相互拆借的利率，是欧洲货币市场主要短期参考利率</td></tr>
  </table>
 '''),
 ('topics', '🔍 专题内容', r'''
  <div class="sec-title">一、债券分类与风险来源</div>
  <table><tr><th>类别</th><th>细分与特征</th></tr>
    <tr><td>中长期国债</td><td>中央政府发行，含通胀保值国债；利率上升会压低既有固定利率债券价格</td></tr>
    <tr><td>联邦机构债、国际债券</td><td>欧洲债券以发行所在国以外的货币标价；外国债券以发行所在国货币计价</td></tr>
    <tr><td>市政债券</td><td>一般责任债券以发行者完全信任和信用为支撑；收益债券以项目运营收益还款；期限可达 30 年</td></tr>
    <tr><td>公司债券</td><td>每半年付息，违约风险高于政府证券；按担保分担保债券、无担保债券、次级无担保债券</td></tr>
    <tr><td>抵押支持证券</td><td>把一组贷款现金流打包证券化，代表对资产池的部分所有权；可调整利率抵押贷款利率随市场变动</td></tr>
  </table>
  <div class="sec-title">二、应税等价收益率</div>
  <div class="formula-box"><div class="formula-name">免税与应税收益的可比换算</div><div class="formula-body">应税等价收益率 = 免税收益率 ÷ (1 − 边际税率)
边际税率 = 1 − 免税收益率 ÷ 应税收益率</div><div class="formula-note">把免税市政债券收益换算成税前应税收益，以便在相同风险条件下比较。</div></div>
  <div class="card"><div class="card-title">例题：税率 28%，选择 6% 应税债券还是 4% 免税市政债券？</div>
    <p>6% 应税债券税后收益率 = 6% × (1 − 28%) = 4.32%，高于 4%，应购买应税债券。</p>
    <p>与 4% 免税收益等价的应税收益率 = 4% ÷ (1 − 28%) = 5.56%，低于实际可获得的 6%，结论一致。</p>
  </div>
  <div class="sec-title">三、股票指数编制</div>
  <div class="formula-box"><div class="formula-name">价格加权平均指数</div><div class="formula-body">p_av = (1 / n) × Σ p_i</div><div class="formula-note">p_i 为第 i 只成份股价格，n 为成份股数量；拆股、更换成份或股票股利后须调低除数 δ，使 Σ p_it ÷ δ = p_av 保持不变。</div></div>
  <div class="formula-box"><div class="formula-name">市值加权指数</div><div class="formula-body">I = (Σ Q_it p_it) ÷ (Σ Q_i0 p_i0) × I_0</div><div class="formula-note">Q 为发行在外股数，p 为价格，I_0 为基期指数；股票拆分不改变总市值，因此指数不受影响。</div></div>
  <table><tr><th>Stock</th><th>期初价</th><th>期末价</th><th>股数（百万）</th><th>期初市值</th><th>期末市值</th></tr>
    <tr><td>ABC</td><td>25</td><td>30</td><td>20</td><td>500</td><td>600</td></tr>
    <tr><td>XYZ</td><td>100</td><td>90</td><td>1</td><td>100</td><td>90</td></tr>
    <tr><td>合计</td><td>—</td><td>—</td><td>—</td><td>600</td><td>690</td></tr>
  </table>
  <div class="card"><p>价格加权指数：期初 (25 + 100) ÷ 2 = 62.5，期末 (30 + 90) ÷ 2 = 60，跌幅 4%。若 XYZ 一拆为二，期初价格变为 50，新除数 d = (25 + 50) ÷ 62.5 = 1.2；期末 (30 + 45) ÷ 1.2 = 62.5，指数不变。</p>
    <p>市值加权指数：690 ÷ 600 × 100 = 115，拆分前后均为 115。到 2010 年为止，计算道琼斯工业平均指数的除数已降至 0.132。</p></div>
  <div class="alert alert-gold">2022 年 11 月 7 日上证综指 3077.82、深证成指 11207.73，不能据此比较两市总值涨幅：两者基期、基点、样本范围与权数均不同。</div>
  <div class="sec-title">四、除权除息基准价</div>
  <div class="formula-box"><div class="formula-name">除权除息参考价</div><div class="formula-body">P_基准 = (股权登记日收盘价 + 配股比例 × 配股价 − 每股所派现金) ÷ (1 + 送股比例 + 配股比例)</div><div class="formula-note">各比例按每股折算，例如「每 10 股送 1 股」为 0.1。例题：10 派 5 送 1 配 2、登记日收盘价 15 元、配股价 10 元，代入得 (15 + 0.2×10 − 0.5) ÷ (1 + 0.1 + 0.2)。</div></div>
  <div class="sec-title">五、期权与期货到期损益</div>
  <table><tr><th>头寸</th><th>到期收益 Payoff</th><th>净利润 Profit</th></tr>
    <tr><td>看涨期权持有人</td><td>max(S_T − X, 0)</td><td>max(S_T − X, 0) − C</td></tr>
    <tr><td>看涨期权立权人</td><td>−max(S_T − X, 0)</td><td>−max(S_T − X, 0) + C</td></tr>
    <tr><td>看跌期权持有人</td><td>max(X − S_T, 0)</td><td>max(X − S_T, 0) − C</td></tr>
    <tr><td>看跌期权立权人</td><td>−max(X − S_T, 0)</td><td>−max(X − S_T, 0) + C</td></tr>
    <tr><td>期货多头</td><td>S_T − F_0</td><td>S_T − F_0</td></tr>
    <tr><td>期货空头</td><td>F_0 − S_T</td><td>F_0 − S_T</td></tr>
  </table>
  <div class="card"><div class="card-title">例题：行权价 48 美元、期权费 3 美元的看涨期权</div>
    <p>到期股价 40 或 45 美元：不行权，利润 −3 美元；股价 50 美元：50 − 48 − 3 = −1 美元；股价 55 美元：55 − 48 − 3 = 4 美元。</p>
  </div>
  <div class="alert alert-blue">看涨期权是<strong>买入的权利</strong>，须支付期权费；期货多头是<strong>买入的义务</strong>，签订合约不需要成本。看跌期权与期货空头的区别同理。</div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="sec-title">重点问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">货币市场与资本市场的主要区别是什么？</div><div class="qa-a"><span class="ans-tag">参考答案</span>货币市场主要交易期限较短、流动性较高的债务工具，常用于短期融资和流动性管理；资本市场主要提供长期债务和权益融资，价格对期限、信用、利率和预期增长更敏感。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">债券、普通股和衍生证券分别代表什么权利或风险？</div><div class="qa-a"><span class="ans-tag">参考答案</span>债券约定利息和本金偿付顺序，持有人是债权人；普通股代表剩余索取权，收益随公司经营变化；期权、期货等衍生证券的价值取决于标的资产或约定变量，可用于套期保值，也会引入杠杆和交易对手风险。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">债券价格与市场利率通常为何反向变化？</div><div class="qa-a"><span class="ans-tag">参考答案</span>固定票息和本金形成的未来现金流，在市场贴现率上升时现值下降；贴现率下降时现值上升。因此其他条件相同时，利率与债券价格反向变动，期限越长、现金流越靠后，价格通常越敏感。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">市值加权指数与价格加权指数的权重逻辑有什么不同？</div><div class="qa-a"><span class="ans-tag">参考答案</span>市值加权指数按成分公司的市场价值决定影响力，价格加权指数按每股价格决定影响力。两者对拆股、增发和高价股的敏感方式不同，读指数时应先理解其编制方法。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么价格加权指数在拆股后必须调整除数？</div><div class="qa-a"><span class="ans-tag">参考答案</span>拆股只是把一股拆成多股并同比例降低价格，并不改变股东财富；若除数不变，价格之和下降会使指数虚假下跌。调低除数后指数维持原值，保证指数连续性。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">练习题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>某债券年票息 60 元，当前市场价格 960 元。按当前收益率定义，其当前收益率是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>60 ÷ 960 = 6.25%。当前收益率只用年度票息除以当前价格，不等于到期收益率，不包含资本利得或损失。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>一项资产期初价格为 100 元，期末价格为 108 元，期间收到现金收入 3 元。持有期收益率是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>(108 − 100 + 3) ÷ 100 = 11%。持有期收益同时计入价格变化和现金收入，分母为期初投入。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>市场利率上升、固定现金流不变时，普通固定利率债券的价格通常会如何变化？<br>A. 上升　B. 下降　C. 保持不变　D. 必然变成面值</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>B。贴现率提高会降低未来固定现金流的现值；实际幅度取决于期限、票息和信用利差。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>投资者边际税率 25%，某免税市政债券收益率 4.5%。与之等价的应税收益率是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>4.5% ÷ (1 − 25%) = 6%。若应税债券收益率高于 6%，选应税债券；低于 6%，选免税债券。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>看涨期权行权价 50 元、期权费 4 元，到期标的价格 58 元。买方到期收益与净利润各是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>到期收益 max(58 − 50, 0) = 8 元；净利润 8 − 4 = 4 元。到期收益不扣期权费，净利润必须扣除。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>两只成份股价格从 25、100 变为 30、90，价格加权指数期初 62.5。若高价股一拆为二，新除数是多少？拆分后期末指数是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>新除数 d = (25 + 50) ÷ 62.5 = 1.2；期末指数 (30 + 45) ÷ 1.2 = 62.5，指数不变。拆股不改变持有人财富，因此指数不应变化。</div></div>
 '''),
 ('key', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="card"><ul class="styled">
    <li>货币市场九类工具的名称、期限与风险特征。</li>
    <li>应税等价收益率换算与债券选择判定。</li>
    <li>价格加权指数的除数调整、市值加权指数不受拆分影响。</li>
    <li>四种期权头寸的到期收益与净利润，期货多空盈亏。</li>
  </ul></div>
  <div class="sec-title">易错辨析</div>
  <div class="alert alert-red"><strong>期权「收益」与「利润」混淆。</strong>题目问 payoff 不扣期权费，问 profit 必须扣除 C；卖方符号与买方完全相反。</div>
  <div class="alert alert-gold"><strong>当前收益率不等于到期收益率。</strong>前者只用年度票息除以市价，忽略买入价与面值之间的资本损益。</div>
  <div class="alert alert-blue"><strong>不同指数点位不可直接比较。</strong>基期、基点、样本与加权方式不同，点位高低没有经济含义。</div>
 '''),
 ],
},
{
 'id': 3, 'file': 'unit/3.html', 'icon': '3', 'group': '市场与工具',
 'title': '证券交易机制', 'tag': 'Chapter 3',
 'subtitle': '发行与承销 · 委托指令 · 竞价成交 · 保证金与卖空 · 成本与监管',
 'source': '3 How Securities Are Traded.pdf',
 'desc': '一二级市场、IPO 定价、三类委托、集合竞价、保证金计算与交易成本',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本章知识框架</div>
  <div class="mindmap"><div class="mindmap-center">证券交易机制</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、发行市场</div><ul class="branch-body">
        <li>一级市场融资、二级市场转手</li>
        <li>审批制 / 核准制 / 注册制</li>
        <li>包销与代销、承销辛迪加</li>
        <li>路演、询价、抑价、绿鞋期权</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、委托与成交</div><ul class="branch-body">
        <li>市价、限价、止损、停止限价</li>
        <li>价格优先、时间优先</li>
        <li>集合竞价与连续竞价</li>
        <li>清算、交收、登记过户</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、杠杆与成本</div><ul class="branch-body">
        <li>初始保证金与维持保证金</li>
        <li>追缴保证金触发价</li>
        <li>卖空的收益与风险不对称</li>
        <li>佣金、过户费、印花税与价差</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、结构与监管</div><ul class="branch-body">
        <li>直接搜索、经纪、交易商、拍卖市场</li>
        <li>做市商与柜台市场</li>
        <li>信息披露、内幕交易约束</li>
        <li>熔断机制与外部监管模式</li>
      </ul></div>
    </div>
  </div>
  <div class="lead">理解一笔交易，不仅要看买卖价格，还要看订单如何进入市场、以何种规则成交、承担哪些成本与杠杆风险。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">核心概念卡片</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">一级市场</div><div class="def">发行人通过承销中介首次或再次发行证券、<em>筹集资金</em>的市场，资金流向发行人。</div></div>
    <div class="concept-item"><div class="term">二级市场</div><div class="def">投资者之间转让已发行证券的市场，提供流动性与持续定价，发行企业不从中获得资金。</div></div>
    <div class="concept-item"><div class="term">市价委托</div><div class="def">不规定具体价格、随行就市，成交迅速且把握性大，但成交价格不确定。</div></div>
    <div class="concept-item"><div class="term">限价委托</div><div class="def">买入限定最高价、卖出限定最低价，价格可控但<em>不保证成交</em>。</div></div>
    <div class="concept-item"><div class="term">止损委托</div><div class="def">股价触及给定上下限价格时自动转为市价委托；停止损失买进价高于当时市价，卖出价低于当前市价。</div></div>
    <div class="concept-item"><div class="term">保证金比例</div><div class="def">账户净权益与持仓市值之比；低于维持保证金要求时收到追加保证金通知。</div></div>
    <div class="concept-item"><div class="term">卖空</div><div class="def">借入证券后卖出，未来再买回归还；价格下跌获利，上涨造成损失，理论损失没有固定上限。</div></div>
    <div class="concept-item"><div class="term">做市商</div><div class="def">持续给出买入报价与卖出报价、以自有账户买卖维持流动性的交易商，收入来自买卖价差。</div></div>
    <div class="concept-item"><div class="term">清算与交收</div><div class="def">清算计算应收应付，交收完成证券和资金的实际转移，登记过户变更证券持有人。</div></div>
    <div class="concept-item"><div class="term">绿鞋期权</div><div class="def">超额配售选择权，允许承销商在市场好时按发行价增加发行一定数量股票以稳定上市后价格。</div></div>
  </div>
 '''),
 ('topics', '🔍 专题内容', r'''
  <div class="sec-title">一、发行制度比较</div>
  <table><tr><th>比较项</th><th>审批制</th><th>核准制</th><th>注册制</th></tr>
    <tr><td>发行指标和额度</td><td>有</td><td>有指标无额度</td><td>无</td></tr>
    <tr><td>主要推荐人</td><td>政府或行业主管部门</td><td>中介机构</td><td>中介机构</td></tr>
    <tr><td>实质判断主体</td><td>证监会和政府</td><td>中介机构和证监会</td><td>中介机构</td></tr>
    <tr><td>发行监管</td><td>证监会实质性审核</td><td>分担实质性审核职责</td><td>证监会形式审核，中介机构实质审核</td></tr>
    <tr><td>市场化程度</td><td>行政体制</td><td>逐步市场化</td><td>完全市场化</td></tr>
  </table>
  <div class="card"><p>审批制于 1999 年 7 月 1 日前实行，核心是两级审批、额度控制和行政干预的发行定价；1993、1994、1996、1997 四年发行额度分别为 50 亿元、55 亿元、150 亿元、300 亿元。核准制自 1999 年 7 月 1 日起实施，注册制于 2023 年 3 月起在主板、科创板、创业板、北交所全面落地。</p></div>
  <div class="sec-title">二、IPO 定价</div>
  <div class="formula-box"><div class="formula-name">市盈率法与市净率法</div><div class="formula-body">新股发行参考价格 = 每股税后利润 × 同类上市公司平均市盈率
新股发行参考价格 = 每股净资产 × 同类上市公司平均市净率</div><div class="formula-note">要求上市公司经营业绩稳定。P/E = 股价 ÷ 每股收益，P/B = 股价 ÷ 每股净资产。</div></div>
  <div class="formula-box"><div class="formula-name">每股收益两种算法</div><div class="formula-body">完全摊薄法：每股税后利润 = 全年利润总额 ÷ 总股本
加权平均法：每股税后利润 = 税后利润总额 ÷ [发行前总股本 + 本次公开发行股本数 × (12 − 发行月份 + 1) ÷ 12]</div></div>
  <div class="card"><div class="card-title">例题：2026 年 8 月发行新股 4000 万股，原股本 1 亿股，预测税后利润 5000 万元，市盈率 20 倍</div>
    <p>完全摊薄法：5000 ÷ 14000 = 0.36 元，发行价 0.36 × 20 = 7.2 元。</p>
    <p>加权平均法：5000 ÷ [10000 + 4000 × (12 − 8 + 1) ÷ 12] = 0.4286 元，发行价 0.4286 × 20 = 8.57 元。</p>
  </div>
  <div class="card"><p>竞价发行分荷兰式（单一价格，以中标最低价为发行价）与美国式（多种价格，以各自出价为发行价）。中国石油 2007 年 10 月 IPO 初步询价区间 15—16.7 元、最终发行价 16.7 元、发行市盈率 22.44 倍；中国南车 2008 年 8 月询价区间 2.1—2.18 元、最终 2.18 元、市盈率 15 倍。</p>
  <p>VA Linux 1999 年 12 月 IPO 发行价 30 美元，上市首日收盘 239.25 美元，日收益率 698%；IPO 显性发行成本约为筹资额的 7%，抑价造成的隐性成本更高。</p></div>
  <div class="sec-title">三、集合竞价与成交规则</div>
  <div class="card"><p>集合竞价成交价依次满足三条：可实现最大成交量；高于该价的买入申报与低于该价的卖出申报全部成交；与该价相同的买方或卖方至少有一方全部成交。两个以上价格符合时，深交所取距上一交易日收盘价最近的价位，上交所取使未成交量最小的申报价格。</p></div>
  <table><tr><th>累计买盘（手）</th><th>价格（元）</th><th>累计卖盘（手）</th><th>最大可成交量（手）</th></tr>
    <tr><td>0</td><td>10.50</td><td>1400</td><td>0</td></tr>
    <tr><td>0</td><td>10.40</td><td>1300</td><td>0</td></tr>
    <tr><td>150</td><td>10.30</td><td>1100</td><td>150</td></tr>
    <tr><td>300</td><td>10.20</td><td>800</td><td>300</td></tr>
    <tr><td>500</td><td>10.10</td><td>300</td><td>300</td></tr>
    <tr><td>800</td><td>10.00</td><td>100</td><td>100</td></tr>
    <tr><td>1300</td><td>9.90</td><td>0</td><td>0</td></tr>
  </table>
  <div class="card"><p>上例中 10.20 元与 10.10 元均可实现最大成交量 300 手。上一交易日收盘价 10.13 元时，深交所取 10.10 元，上交所按未成交量最小也取 10.10 元，两所结果相同；若收盘价改为 10.18 元，结果会不同。</p></div>
  <div class="sec-title">四、保证金与卖空计算</div>
  <div class="formula-box"><div class="formula-name">融资买入保证金比例</div><div class="formula-body">保证金比例 = 权益 ÷ 证券市值 = (N × P − 借入资金) ÷ (N × P)</div><div class="formula-note">N 为股数，P 为股价；初始保证金 50%—100%，维持保证金是权益价值的最低要求。</div></div>
  <div class="card"><div class="card-title">例题：X Corp 股价 70 美元，初始保证金 50%，维持保证金 40%，买入 1000 股</div>
    <p>初始市值 70000 美元、借款 35000 美元、权益 35000 美元。股价跌到 60 美元时权益 25000 美元、保证金比例 41.67%、收益率 −28.57%；若全用自有资金，收益率仅 −14.28%。</p>
    <p>追缴保证金触发价：(1000P − 35000) ÷ 1000P = 40%，解得 P = 58.33 美元。</p>
  </div>
  <div class="formula-box"><div class="formula-name">卖空保证金比例</div><div class="formula-body">净权益 = 初始保证金 − (所借股票市值 − 卖出收益)
保证金比例 = 净权益 ÷ 所借股票市值</div></div>
  <div class="card"><p>例题：Z Corp 卖空 100 股，初始价 100 美元，初始保证金 50%、维持保证金 30%。卖出收益 10000 美元、保证金 5000 美元，抵押在券商处共 15000 美元。股价升到 110 美元时权益 4000 美元、保证金比例 36%、收益率 −20%；追缴触发价由 (15000 − 100P) ÷ 100P = 30% 解得 P = 115.38 美元。</p></div>
  <div class="sec-title">五、交易成本与保本卖出价</div>
  <div class="card"><p>显性成本包括佣金、过户费、印花税；隐性成本包括买卖价差、市场冲击与延迟成交损失。A 股佣金不得高于成交金额的 3‰，每笔不足 5 元按 5 元收取；上交所 A 股过户费为成交面额 1‰、起点 1 元，深交所免收；印花税基本税率 0.1% 且单向征收。</p></div>
  <div class="card"><div class="card-title">例题：12 元买入 A 股 10000 股，佣金 2‰、卖方印花税 1‰、过户费按面额 1‰</div>
    <p>卖出收入 = 10000P − 10000P(0.002 + 0.001) − 10000 × 0.001 = 9970P − 10；买入支出 = 120000 + 120000 × 0.002 + 10 = 120250。</p>
    <p>保本条件 9970P − 10 − 120250 ≥ 0，解得 P ≥ 12.0622，即 12.07 元。</p>
  </div>
  <div class="sec-title">六、熔断机制</div>
  <table><tr><th>DJIA 跌幅</th><th>措施</th><th>时间条件</th></tr>
    <tr><td>10%</td><td>暂停交易 1 小时</td><td>下午 2:00 前</td></tr>
    <tr><td>10%</td><td>暂停交易 0.5 小时</td><td>下午 2:00—2:30</td></tr>
    <tr><td>20%</td><td>暂停交易 2 小时</td><td>下午 1:00 前</td></tr>
    <tr><td>20%</td><td>暂停交易 1 小时</td><td>下午 1:00—2:00 或 2:00 后</td></tr>
    <tr><td>30%</td><td>闭市</td><td>不论时间</td></tr>
  </table>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="sec-title">重点问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">一级市场和二级市场分别解决什么问题？</div><div class="qa-a"><span class="ans-tag">参考答案</span>一级市场是发行人首次或后续发行证券、筹集资金的市场；二级市场让投资者之间转让已发行证券，提供流动性和持续价格发现。二级市场活跃有助于发行，但成交款通常支付给卖方而非发行人。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">市价单与限价单如何取舍？</div><div class="qa-a"><span class="ans-tag">参考答案</span>市价单优先追求尽快成交，但成交价格可能偏离下单时看到的报价；限价单限定可接受价格，控制价格但不能保证成交。选择取决于流动性、时效和价格敏感度。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">保证金交易为什么会放大收益和损失？</div><div class="qa-a"><span class="ans-tag">参考答案</span>投资者只投入部分自有资金，却承担更大名义头寸的价格变化。资产上涨时权益回报被放大；下跌时自有权益更快减少，并可能触发追加保证金或被强制平仓。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">卖空需要哪些条件，风险有什么特点？</div><div class="qa-a"><span class="ans-tag">参考答案</span>卖空需借入证券后卖出，未来再买回归还。价格下跌可获利，价格上涨则需更高成本买回，理论损失可能持续扩大；还要考虑借券成本、可借数量与强制召回。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">止损委托与限价委托在执行条件上有何区别？</div><div class="qa-a"><span class="ans-tag">参考答案</span>限价买入价低于当前市价、限价卖出价高于当前市价；止损买入价高于当前市价、止损卖出价低于当前市价。止损触发后转为市价单，实际成交价仍可能偏离触发价。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">练习题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>投资者以 50 元买入 100 股，初始保证金比例 50%，忽略费用。初始自有资金和借款各是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>头寸价值 5000 元；自有资金 2500 元，借款 2500 元。股价每变动 1 元，账户净值变动 100 元，约为初始自有资金的 4%。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>希望限制最高买入价格、并接受订单可能无法成交，应选择哪类指令？<br>A. 市价买单　B. 限价买单　C. 卖空指令　D. 止损卖单</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>B。买入限价单将成交价限制在限价或更低，但市场价格未达到限价时可能不成交。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>说明为什么交易成本不仅是佣金。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>交易成本还包括买卖价差、市场冲击、税费和信息或执行成本；大额或低流动性订单可能因价格冲击付出明显成本。分析净收益时应把显性费用与隐性价格损失一并纳入。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>以 70 美元融资买入 1000 股，借款 35000 美元，维持保证金 40%。追缴保证金的触发价是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>由 (1000P − 35000) ÷ 1000P = 40% 解得 P = 58.33 美元。股价跌破该价位即收到追加保证金通知。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>某公司 8 月发行新股 4000 万股，原股本 1 亿股，预测税后利润 5000 万元，市盈率 20 倍。用加权平均法计算发行价。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>加权平均股本 = 10000 + 4000 × 5 ÷ 12 = 11666.67 万股；每股税后利润 = 5000 ÷ 11666.67 = 0.4286 元；发行价 = 0.4286 × 20 = 8.57 元。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>某股票集合竞价中，10.20 元与 10.10 元均可实现最大成交量，上一交易日收盘价 10.13 元。深交所成交价定为多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>10.10 元。两个以上价格满足前三条规则时，深交所取距上一交易日收盘价最近的价位。</div></div>
 '''),
 ('key', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="card"><ul class="styled">
    <li>一级市场与二级市场的资金流向差异。</li>
    <li>市价、限价、止损三类指令的成交条件与触发方向。</li>
    <li>融资保证金比例与追缴触发价的计算。</li>
    <li>集合竞价三条规则与两所的取舍差异。</li>
  </ul></div>
  <div class="sec-title">易错辨析</div>
  <div class="alert alert-red"><strong>卖空的最大损失没有上限。</strong>价格上涨时买回成本随之上升，与买入股票「最多亏完本金」完全不同。</div>
  <div class="alert alert-gold"><strong>止损指令不保证成交价。</strong>触发后转为市价单，暴跌时实际成交价可能远低于指定价。</div>
  <div class="alert alert-blue"><strong>保本卖出价必须计入双边费用。</strong>买入佣金、卖出佣金、印花税、过户费都要纳入，否则会低估保本价。</div>
 '''),
 ],
},
{
 'id': 4, 'file': 'unit/4.html', 'icon': '4', 'group': '市场与工具',
 'title': '共同基金与投资公司', 'tag': 'Chapter 4',
 'subtitle': '组织形式 · 份额机制 · 净值计算 · 费用与总回报',
 'source': '4 Mutual Funds and Other Investment Companies.pdf',
 'desc': '开放式与封闭式基金、ETF 与 LOF、净值、申赎与费用结构',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本章知识框架</div>
  <div class="mindmap"><div class="mindmap-center">共同基金与投资公司</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、投资公司功能</div><ul class="branch-body">
        <li>汇集小额资金形成组合</li>
        <li>专业管理与资产分散</li>
        <li>份额可分割、行政记录</li>
        <li>投资者仍承担组合风险与费用</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、组织形式</div><ul class="branch-body">
        <li>开放式：份额随申赎变化</li>
        <li>封闭式：份额固定、二级市场交易</li>
        <li>ETF：一篮子申赎与场内交易</li>
        <li>LOF：场内交易与场外申赎并存</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、净值与申赎</div><ul class="branch-body">
        <li>NAV = 净资产 ÷ 份额总数</li>
        <li>未知价原则</li>
        <li>净申购金额与申购份额</li>
        <li>分红后净值相应下降</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、收益与成本</div><ul class="branch-body">
        <li>净值变化 + 利息股利 + 资本利得分配</li>
        <li>前端 / 后端申购费、赎回费</li>
        <li>管理费、销售服务费</li>
        <li>组合交易成本与跟踪误差</li>
      </ul></div>
    </div>
  </div>
  <div class="lead">投资公司汇集众多投资者的资金形成证券组合，降低个人直接投资的门槛；投资者仍需理解基金结构、投资政策、净值和费用。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">核心概念卡片</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">净资产值（NAV）</div><div class="def">基金资产按估值规则计价后扣除负债所得的净资产，除以流通份额即为<em>每份基金净值</em>。</div></div>
    <div class="concept-item"><div class="term">开放式基金</div><div class="def">按规则向基金申购新份额或赎回份额，份额规模随资金流入流出变化，申赎价格依据基金净值。</div></div>
    <div class="concept-item"><div class="term">封闭式基金</div><div class="def">发行份额相对固定，投资者通常在交易所彼此交易，市价可能高于或低于净值，形成折价或溢价。</div></div>
    <div class="concept-item"><div class="term">ETF</div><div class="def">通常跟踪一篮子证券，可在交易所买卖，并通过申购赎回机制与标的组合联系，套利机制影响折溢价。</div></div>
    <div class="concept-item"><div class="term">LOF</div><div class="def">同时提供场内交易和场外申购赎回的基金，具体转换与申赎规则视基金合同而定。</div></div>
    <div class="concept-item"><div class="term">指数基金</div><div class="def">按指数规则配置证券，目标是跟踪而非主动战胜相应基准。</div></div>
    <div class="concept-item"><div class="term">费用率</div><div class="def">衡量持续运营费用对基金资产或投资者回报的影响，长期复利下对净回报侵蚀明显。</div></div>
    <div class="concept-item"><div class="term">未知价原则</div><div class="def">投资者提交申赎申请时当日最终净值尚未完成估值，按申请日收市后计算并公布的净值结算。</div></div>
  </div>
  <div class="sec-title">投资政策分类</div>
  <div class="card"><p>货币市场基金、股票基金、固定收益基金、全球基金、平衡基金、资产配置基金、指数基金和行业基金的持仓目标与风险来源不同。判断基金应看招募说明书中的策略、基准、限制和风险，而不只是名称。</p></div>
 '''),
 ('topics', '🔍 专题内容', r'''
  <div class="sec-title">一、开放式与封闭式基金对比</div>
  <table><tr><th>比较项</th><th>开放式基金</th><th>封闭式基金</th></tr>
    <tr><td>份额数量</td><td>随申购赎回变化</td><td>发行后相对固定</td></tr>
    <tr><td>交易对手</td><td>向基金公司申购或赎回</td><td>在二级市场与其他投资者交易</td></tr>
    <tr><td>价格基础</td><td>基金份额净值</td><td>市场供求形成的市价</td></tr>
    <tr><td>折溢价</td><td>一般不存在</td><td>市价可偏离净值，出现折价或溢价</td></tr>
    <tr><td>流动性来源</td><td>基金按规则接受申赎</td><td>二级市场成交活跃度</td></tr>
  </table>
  <div class="sec-title">二、净值与总回报公式</div>
  <div class="formula-box"><div class="formula-name">每份基金净值</div><div class="formula-body">NAV = (基金资产 − 基金负债) ÷ 基金份额总数</div><div class="formula-note">资产按估值规则计价，是基金份额估值和开放式基金申购赎回的基础。</div></div>
  <div class="formula-box"><div class="formula-name">基金持有期总回报</div><div class="formula-body">总回报 = (期末 NAV − 期初 NAV + 期间分配) ÷ 期初 NAV</div><div class="formula-note">必须把利息、股利和资本利得分配计入，只比较净值变化会低估收益。</div></div>
  <div class="formula-box"><div class="formula-name">净申购金额</div><div class="formula-body">净申购金额 = 申购金额 ÷ (1 + 申购费率)
申购份额 = 净申购金额 ÷ 基金单位净值</div><div class="formula-note">前端收费先从申购金额中扣除，剩余部分才用于购买份额。</div></div>
  <div class="card"><div class="card-title">例题一</div><p>基金资产 1.08 亿元、负债 800 万元、总份额 1 亿份，每份净值 = (1.08 亿 − 800 万) ÷ 1 亿 = 1 元。</p></div>
  <div class="card"><div class="card-title">例题二</div><p>期初净值 1.20 元、期末净值 1.26 元、每份现金分红 0.03 元，总回报 = (1.26 − 1.20 + 0.03) ÷ 1.20 = 7.5%。若忽略分红，只得到 5%。</p></div>
  <div class="sec-title">三、费用结构</div>
  <table><tr><th>费用类型</th><th>发生时点</th><th>影响</th></tr>
    <tr><td>前端申购费 / 后端申购费</td><td>买入或赎回时</td><td>直接减少实际投入或赎回所得</td></tr>
    <tr><td>赎回费</td><td>赎回份额时</td><td>短期持有成本更高</td></tr>
    <tr><td>管理费、销售服务费</td><td>持续从基金资产计提</td><td>长期复利下侵蚀净回报</td></tr>
    <tr><td>组合交易成本</td><td>基金买卖证券时</td><td>体现在净值中，不易直接观察</td></tr>
  </table>
  <div class="sec-title">四、收益构成与净值联动</div>
  <div class="card"><p>基金回报来自净值变化、利息收入、股利收入和资本利得分配。分配现金后基金资产减少，净值相应下降，因此分红本身不是额外收益；评价时应把现金分红与净值变化合并为总回报。未知价原则避免投资者基于未公布的最终价格进行确定性套利。</p></div>
  <div class="alert alert-blue">比较基金时不能只看历史收益率，还要结合风险、基准、策略稳定性、费用、跟踪误差、流动性和收益形成过程；较高收益可能来自更高风险或市场风格暴露。</div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="sec-title">重点问答</div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">开放式基金与封闭式基金在份额和交易价格上有什么不同？</div><div class="qa-a"><span class="ans-tag">参考答案</span>开放式基金按规则申购赎回，份额随资金流入流出变化，申赎价格通常依据基金净值；封闭式基金份额相对固定，投资者主要在二级市场彼此交易，市价会相对净值出现折价或溢价。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">ETF 和 LOF 有什么共同点与区别？</div><div class="qa-a"><span class="ans-tag">参考答案</span>两者都能在场内交易，也与基金净值相关。ETF 通常以一篮子证券申购赎回并跟踪指数，场内交易和套利机制是其重要特征；LOF 可同时提供场内交易与场外申赎，具体转换、申赎规则依基金合同而定。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么开放式基金申购赎回采用「未知价」原则？</div><div class="qa-a"><span class="ans-tag">参考答案</span>投资者提交申请时，当日最终净值往往尚未完成估值，因此按申请日收市后计算并公布的净值结算。该机制避免投资者基于未公布的最终价格进行确定性套利。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">基金分红后净值下降，是否意味着投资者必然亏损？</div><div class="qa-a"><span class="ans-tag">参考答案</span>不必然。基金分红把基金资产的一部分转为投资者现金，除息后净值相应下降；评估收益要把现金分红与净值变化合并计算总回报。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">投资公司提供的服务是否消除了投资风险？</div><div class="qa-a"><span class="ans-tag">参考答案</span>没有。专业管理和分散投资降低了个人直接投资的门槛并减少了公司特有风险，但投资者仍承担组合的市场风险、费用以及管理与跟踪偏差。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">练习题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>基金资产 1.08 亿元、负债 800 万元、总份额 1 亿份。每份基金净值是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>(1.08 亿元 − 800 万元) ÷ 1 亿份 = 1 元/份。先从资产中扣除负债，再除以基金份额总数，注意单位保持一致。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>某基金期初净值 1.20 元，期末净值 1.26 元，期间每份现金分红 0.03 元。忽略税费，持有期总回报是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>(1.26 − 1.20 + 0.03) ÷ 1.20 = 7.5%。现金分红必须纳入总回报，不能只用期末与期初净值之差。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>投资者以 10000 元申购某基金，前端申购费率 1.5%，当日净值 1.25 元。可获得的份额是多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>净申购金额 = 10000 ÷ 1.015 = 9852.22 元；份额 = 9852.22 ÷ 1.25 = 7881.78 份。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>长期比较基金时，为什么不能只比较历史收益率？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>还要结合风险、基准、策略稳定性、费用、跟踪误差、流动性和收益形成过程。历史收益是特定期间的结果，较高收益也可能来自更高风险或市场风格暴露。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>封闭式基金市价低于每份净值，说明什么？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>出现折价，即二级市场交易价格低于基金净资产对应的份额价值。折价反映供求、流动性、预期与情绪，不能等同于基金资产本身亏损。</div></div>
 '''),
 ('key', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="card"><ul class="styled">
    <li>NAV 计算与未知价原则。</li>
    <li>开放式、封闭式、ETF、LOF 的份额与交易机制差异。</li>
    <li>总回报公式中现金分配不可遗漏。</li>
    <li>各类费用对长期净回报的侵蚀。</li>
  </ul></div>
  <div class="sec-title">易错辨析</div>
  <div class="alert alert-red"><strong>把分红当作额外收益。</strong>分红后净值同步下降，只有「净值变化 + 分配」才是完整回报。</div>
  <div class="alert alert-gold"><strong>混淆基金净值与二级市场交易价格。</strong>封闭式基金、ETF 的市价可偏离净值，二者不是同一个数。</div>
 '''),
 ],
},
]
