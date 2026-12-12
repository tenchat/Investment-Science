// 章节清单：id 必须唯一，file 为相对于 index.html 的路径。
// 严格排除不考的 Ch7 基本面分析与《技术分析》专题。
const units = [
  {
    id: '0',
    badge: '考前必读',
    title: '考情总览与备考攻略',
    file: 'unit/0-exam.html',
    icon: '🎯',
    stars: '★★★★★ 考情总纲',
    core: true,
    desc: '题型分值、严格排除范围（不考基本面与技术分析）、全书星级权重地图、听记勘误、四大易错点及课堂划重点原声实录。'
  },
  {
    id: 'mindmap',
    badge: '全景速记',
    title: '全书 XMind 思维导图',
    file: 'unit/mindmap.html',
    icon: '🗺️',
    stars: '★★★★★ 11章·971节点',
    core: true,
    desc: '4 级详尽交互式 XMind 知识导图：覆盖全部 11 个必考章节（205 个原子考点 / 702 条详写），支持左右导图/逻辑图切换、单章专注、背诵遮罩与双指缩放。'
  },
  {
    id: 'papers',
    badge: '打印刷卷',
    title: '模拟卷与专题刷题库',
    file: 'unit/papers.html',
    icon: '📄',
    stars: '★★★★★ 30份PDF+ZIP',
    core: true,
    desc: '汇集知识点汇总、章节练习、模拟卷 A–E 及答案册、10 套计算专题卷（120 题）、6 套简答分析背诵卷（48 题）与全套 ZIP 打包下载。'
  },
  {
    id: '1',
    badge: '第一篇',
    title: '第一章 投资环境',
    file: 'unit/1.html',
    icon: '01',
    stars: '★★ 基础导入',
    core: false,
    desc: '实物资产与金融资产定义与区分（高频选择）、投资三要素与金融市场经济功能。'
  },
  {
    id: '2',
    badge: '第一篇',
    title: '第二章 资产类别和金融工具',
    file: 'unit/2.html',
    icon: '02',
    stars: '★★★★ 高频计算+简答',
    core: false,
    desc: '回购/欧洲美元、市政债免税等价、除权除息基准价、道琼斯/市值指数、期权与期货对比及可赎回债。'
  },
  {
    id: '3',
    badge: '第一篇',
    title: '第三章 证券如何交易',
    file: 'unit/3.html',
    icon: '03',
    stars: '★★★★★ 必考计算大题',
    core: true,
    desc: '一二级市场、注册制演变、四类市场与委托指令、集合/连续竞价、交易费用及融资融券保证金追加计算。'
  },
  {
    id: '4',
    badge: '第一篇',
    title: '第四章 共同基金与投资公司',
    file: 'unit/4.html',
    icon: '04',
    stars: '★★★★ 简答+外扣法',
    core: false,
    desc: '资产净值 NAV、开放式 vs 封闭式区别、ETF 一二级市场套利原理、基金分类、外扣法份额与净收益计算。'
  },
  {
    id: '5',
    badge: '第二篇',
    title: '第五章 风险厌恶与资本配置',
    file: 'unit/5.html',
    icon: '05',
    stars: '★★★★★ 核心直线',
    core: true,
    desc: '风险收益指标、效用函数与无差异曲线、资本配置线 CAL、夏普比率与最优配置比例 y*、四线对比框架。'
  },
  {
    id: '6',
    badge: '第二篇',
    title: '第六章 最优风险资产组合',
    file: 'unit/6.html',
    icon: '06',
    stars: '★★★★★ 必考计算大题',
    core: true,
    desc: '系统与非系统风险分解、两资产方差与最小方差组合、有效前沿、切点最优风险组合计算及分离定理。'
  },
  {
    id: '7',
    badge: '拓展选学',
    title: '第七章 宏观、行业与财务报表分析（期末不考）',
    file: 'unit/7.html',
    icon: '07',
    stars: '🧭 实战拓展 · 不考',
    core: false,
    desc: '【期末不考·实战补充】自上而下分析闭环、汇率回报、美林时钟、经营/财务杠杆、波特五力、杜邦分解、EVA 与四大财务红旗。'
  },
  {
    id: '8',
    badge: '第二篇',
    title: '第八章 指数模型',
    file: 'unit/8.html',
    icon: '08',
    stars: '★★★★★ 核心风险分解',
    core: true,
    desc: '单因素与单指数模型、系统/非系统风险分解、证券特征线 SCL、基于指数模型的最优组合及 α 选股判断。'
  },
  {
    id: '9',
    badge: '第三篇',
    title: '第九章 资本资产定价模型 CAPM',
    file: 'unit/9.html',
    icon: '09',
    stars: '★★★★★ 均衡定价+四线',
    core: true,
    desc: 'CAPM 假设与放松、证券市场线 SML、均衡 α=0、CAPM 与单指数模型联系区别、CAL/CML/SML/SCL 四线终极对比。'
  },
  {
    id: '10',
    badge: '第三篇',
    title: '第十章 套利定价理论与多因素模型',
    file: 'unit/10.html',
    icon: '10',
    stars: '★★★★ 无套利+简答',
    core: false,
    desc: 'APT 三大假设、一价定律与无套利推导 SML、APT 与 CAPM 深度对比、Fama-French 三因素/五因素核心直觉。'
  },
  {
    id: '11',
    badge: '第三篇',
    title: '第十一章 有效市场与行为金融',
    file: 'unit/11.html',
    icon: '11',
    stars: '★★★ 选择高频+简答',
    core: false,
    desc: '随机漫步与有效市场假说、弱/半强/强有效情境判别；行为金融信息处理误差与行为偏误（约2分选择）。'
  },
  {
    id: '12',
    badge: '第四篇',
    title: '第十二章 股权估值模型',
    file: 'unit/12.html',
    icon: '12',
    stars: '★★★★★ 必考计算大题',
    core: true,
    desc: '股利贴现模型 DDM（分子用 D1 非 D0）、领先市盈率 P0/E1 与 PVGO、自由现金流 FCFF/FCFE（折旧先减后加）。'
  },
  {
    id: 'ta',
    badge: '拓展选学',
    title: '专题：技术分析实战精要（期末不考）',
    file: 'unit/ta.html',
    icon: 'TA',
    stars: '🧭 实战拓展 · 不考',
    core: false,
    desc: '【期末不考·实战补充】三大假设与四维空间、量价理论五大法则、K线解剖与经典组合、道氏理论、艾略特波浪与六大价格形态。'
  }
];

const STORAGE_KEY = 'investments_cqu_review_progress_v1';
const sidebar = document.querySelector('#sidebar');
const nav = document.querySelector('#navList');
const welcome = document.querySelector('#welcome');
const wrap = document.querySelector('#frameWrap');
const frame = document.querySelector('#frame');
const mobile = document.querySelector('#mobileToggle');
const collapse = document.querySelector('#collapse');
const chapterGrid = document.querySelector('#chapterGrid');
const progressText = document.querySelector('#progressText');
const progressFill = document.querySelector('#progressFill');

function getReviewed() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}');
  } catch {
    return {};
  }
}

function setReviewedMap(map) {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(map));
  } catch {}
}

function updateProgressUI() {
  const reviewed = getReviewed();
  const doneCount = units.filter(u => reviewed[u.id]).length;
  if (progressText) progressText.textContent = `${doneCount}/${units.length}`;
  if (progressFill) progressFill.style.width = `${units.length ? Math.round((doneCount / units.length) * 100) : 0}%`;

  nav.querySelectorAll('[data-id]').forEach(btn => {
    btn.classList.toggle('reviewed', !!reviewed[btn.dataset.id]);
  });
  chapterGrid.querySelectorAll('[data-card-id]').forEach(card => {
    const isDone = !!reviewed[card.dataset.cardId];
    card.classList.toggle('reviewed', isDone);
    const status = card.querySelector('.status-tag');
    if (status) status.textContent = isDone ? '✓ 已复习' : '进入学习 →';
  });
}

function buildNav() {
  nav.innerHTML = '';

  const homeBtn = document.createElement('button');
  homeBtn.type = 'button';
  homeBtn.className = 'nav-item';
  homeBtn.dataset.home = 'true';
  homeBtn.innerHTML = `
    <span class="nav-icon">🏠</span>
    <span class="nav-text-wrap">
      <span class="nav-text">总览主页</span>
    </span>
  `;
  homeBtn.addEventListener('click', () => selectUnit(null, true));
  nav.appendChild(homeBtn);

  units.forEach(u => {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'nav-item';
    b.dataset.id = u.id;
    b.title = `${u.title}（${u.stars}）`;
    b.innerHTML = `
      <span class="nav-icon">${u.icon}</span>
      <span class="nav-text-wrap">
        <span class="nav-text">${u.title}</span>
        <span class="nav-stars ${u.core ? 'core' : ''}">${u.stars}</span>
      </span>
      <span class="nav-done-dot" title="已复习">✓</span>
    `;
    b.addEventListener('click', () => selectUnit(u.id, true));
    nav.appendChild(b);
  });
}

function buildWelcomeCards() {
  chapterGrid.innerHTML = '';
  units.forEach(u => {
    const card = document.createElement('button');
    card.type = 'button';
    card.className = `chapter-card ${u.core ? 'is-core' : ''}`;
    card.dataset.cardId = u.id;
    card.innerHTML = `
      <div class="chapter-card-top">
        <span class="ch-badge">${u.badge}</span>
        <span class="ch-stars ${u.stars.startsWith('★★★★★') ? 'five' : ''}">${u.stars}</span>
      </div>
      <h4>${u.title}</h4>
      <p>${u.desc}</p>
      <div class="chapter-card-foot">
        <span class="status-tag">进入学习 →</span>
      </div>
    `;
    card.addEventListener('click', () => selectUnit(u.id, true));
    chapterGrid.appendChild(card);
  });
}

function selectUnit(id, push = false) {
  const unit = units.find(u => u.id === id);
  welcome.style.display = unit ? 'none' : 'block';
  wrap.classList.toggle('active', !!unit);

  nav.querySelectorAll('.nav-item').forEach(b => {
    if (b.dataset.home) {
      b.classList.toggle('active', !unit);
    } else {
      b.classList.toggle('active', !!unit && b.dataset.id === unit.id);
    }
  });

  if (unit) {
    if (frame.getAttribute('src') !== unit.file) {
      frame.src = unit.file;
    }
    frame.title = unit.title;
  }

  if (push) {
    try {
      const url = new URL(location.href);
      unit ? url.searchParams.set('unit', unit.id) : url.searchParams.delete('unit');
      history.pushState(null, '', url);
    } catch {}
  }

  sidebar.classList.remove('open');
  mobile.setAttribute('aria-expanded', 'false');
}

document.querySelectorAll('[data-jump]').forEach(btn => {
  btn.addEventListener('click', () => selectUnit(btn.dataset.jump, true));
});

mobile.addEventListener('click', () => {
  const open = sidebar.classList.toggle('open');
  mobile.setAttribute('aria-expanded', String(open));
});

collapse.addEventListener('click', () => {
  const closed = sidebar.classList.toggle('collapsed');
  collapse.setAttribute('aria-expanded', String(!closed));
  try {
    localStorage.setItem('studySidebarCollapsed', String(closed));
  } catch {}
});

try {
  if (localStorage.getItem('studySidebarCollapsed') === 'true') {
    sidebar.classList.add('collapsed');
  }
} catch {}
collapse.setAttribute('aria-expanded', String(!sidebar.classList.contains('collapsed')));

window.addEventListener('message', e => {
  if (e.data && e.data.type === 'strategy-review-toggle') {
    const map = getReviewed();
    map[e.data.unitId] = !!e.data.reviewed;
    setReviewedMap(map);
    updateProgressUI();
  } else if (e.data && e.data.type === 'strategy-jump') {
    selectUnit(e.data.unitId, true);
  }
});

window.addEventListener('storage', e => {
  if (e.key === STORAGE_KEY) updateProgressUI();
});

window.addEventListener('popstate', () => {
  selectUnit(new URLSearchParams(location.search).get('unit'), false);
});

buildNav();
buildWelcomeCards();
updateProgressUI();
selectUnit(new URLSearchParams(location.search).get('unit'), false);
