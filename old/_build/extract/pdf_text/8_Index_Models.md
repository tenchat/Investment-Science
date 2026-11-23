<!-- Page 1 -->

# Investments

Yu Zhang School of Economics and Business Administration, Chongqing University

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 2 -->

# 投资学

张昱 重庆大学经济与工商管理学院

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 3 -->

CHAPTER8 IndexModels

### 指数模型

2026-10-20 3

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 4 -->

## 本章内容

o A SINGLE-FACTOR SECURITYMARKET 单因素证券市场 o THE SINGLE-INDEXMODEL 单指数模型 o ESTIMATING THE SINGLE-INDEXMODEL 单指数模型的估计 o PORTOFLIO CONSTRUCTIONANDTHE SINGLE-INDEX MODEL 投资组合构建和单指数模型 o 指数模型在组合管理中的实际应用

2026-10-20 4

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 5 -->

o 8.1 A SINGLE-FACTORSECURITYMARKET

## 单因素证券市场

2026-10-20 5

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 6 -->

o Markowitz optimal model. 马科维茨最优资产组合选择模 型在实际运用过程中可能存在如下三个方面的缺陷： n 第一 ，计算量特别大 对于由无风险资产和n种风险资产组成的投资组合，按照 马科维茨最优资产选择模型，需要估计n个期望收益、n个 方差（或标准差）和n(n-1)/2个协方差（或相关系数）， 计算量非常巨大。

# 单因素证券市场

2026-10-20 6   n i p i i E r w E r 1 ( ) ( )

         n

i n

j j i i j ij n

i p wi i w w 1 1, 2 1 2 2 2   

1 1    n i wi 总计算量为： ( 1) (3) 22 n nnn n n    

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 7 -->

例如: Suppose analyze50stocks。假设 要构建一个由50支股票组成的投资组合，则

n 需要估计的期望收益数量：50 n 需要估计的方差或标准差数量：50 n 需要估计的协方差数量：1225 共计1325

## 单因素证券市场

2026-10-20 7

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 8 -->

n Errors in the assessment or estimationof correlation coefficients. 第二，对资产组合中各个资产之间的相关系数的估计

### 可能会出现误差，进而可能导致无意义的结果。例如，假设三种资产

### A、B、C的标准差和相关系数如下表所示：

n 则资产组合 的方差为：

# 单因素证券市场

2026-10-20 8 资产 标准差 （%） 相关系数矩阵 资产A 资产B 资产C

A 20 1.00 0.90 0.90 B 20 0.90 1.00 0.00 C 20 0.90 0.00 1.00

p A B C r  r  r  r 2 2 2 2

2 2 2 2 2 2

0.2 0.2 0.2 2\*0.9\*0.2\*0.2 2\*0.9\*0.2\*0.2 2\*0\*0.2\*0.2 0.12 0.072 0.072 0.024  p   A  B  C   AB A B   AC A C   BC B C

          

### 上述计算出来的方差显然是与实际值不相符合的！但方差实际值可

### 能又是难以知道的。

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 9 -->

n 第三，马克维茨最优资产选择模型只能利用历史数据对最 优资产组合进行选择，而无法提供证券风险溢价的预测方 法。

n 从上述分析可以看到，马科维茨最优资产组合模型虽然在 理论上可以计算出最优投资组合，但在实际应用中却面临 着很多困难。基于此，有必要建立一个更加简化和实用的 模型来对投资组合问题进行研究。事实上，在现实世界中， 各种证券（风险资产）都有可能受到一个或几个共同因素 的影响，进而使这些证券之间存在关联性。因素模型就是 基于这种思想建立起来的。

# 单因素证券市场

2026-10-20 9

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 10 -->

## 因素模型

n 因素模型的基本思想： 因素模型认为，证券间关联性的存在是因为某 些相同的外部经济因素会对各种证券同时产生影响

，在这些共同经济因素的作用下，不同的证券会发 生相同（或相似）的变动。因此，因素模型试图从 分析对各种证券收益率产生共同影响的相关因素着 手考虑证券间的关联性，而不是像马科维茨理论那 样从证券协方差的角度考虑关联性。 不同的影响因素可以对证券产生不同的风险：

2026-10-20 10

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 11 -->

# 因素模型

oMarket risk, systematic risk, non-diversifiablerisk:that comes from conditions in the general economy, suchas business cycle, inflation, interest rate, andexchangerate. 市场风险（系统风险、不可分散的风险）：来源于整个经济体，如经 济周期、通胀、自然资源成本、利率和汇率等。

---the risk that remains even after diversification.即使在分散 化后，这些风险仍然存在。 oUnique risk, firm-specific risk, non-systemrisk, diversifiable risk: there are firm-specific influences,suchas success in research and development, personnel changes. These factors affected one stock without noticeably affecting other firms in the economy. 个体风险（企业特定风险、 非系统性风险、可分散化风险）：企业特定的影响，如新产品研发成 败、人事变动等。这些因素只影响特定企业发行的证券，对其他企业 没有显著影响。

---the risk that can be eliminated by diversification.可以通 过分散化消除这类风险。 2026-10-20 11

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 12 -->

## 因素模型

o Factor models are statistical models designed to estimate systematicandfirm- specific risk for a particular securityor portfolio. 因素模型是用于估计特定股票或证券组 合的系统风险和企业特定风险的统计模型。

o 根据影响因素个数的不同，因素模型可以分为单因 素模型和多因素模型。

2026-10-20 12

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 13 -->

# 因素模型

2026-10-20

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 14 -->

# 因素模型

2026-10-20

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 15 -->

# 因素模型

2026-10-20

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 16 -->

o Suppose one macroeconomic indicator affectthe

### whole security market; Remaininguncertaintyin

stock return is firm-specific. 假定某种宏观经济指标影响

### 着整个证券市场，股票收益其余的不确定性则受企业特定因

### 素的影响。则某种证券i的收益可表示为：

n E(ri) is the expected return on the securityasof the beginning of the holding period. E(ri)为证券i持有期开始时的期 望收益率。 n mi is the impact of unanticipated macro eventsonthe security’s return, and E(mi)=0。mi为非预期的宏观经济因素变 动对证券i收益的影响，E(mi)=0。 n ei is the the impact of unanticipated firm-specificevents, and E(ei)=0。 ei为非预期的特定企业因素证券i收益的影响， E(ei)=0。

# 单因素模型

i  i  i i r  E r  m  e

2026-10-20 16

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 17 -->

o If denote the unanticipatedmacrofactor by F。如果用F表示影响证券市场收益的共同的宏 观经济因素，则可以得到

where, βi is the sensitivitycoefficientof macro-events.--- SingleFactorModel。其中， βi为证券i对宏观经济因素的敏感系数，该模型就 是单因素模型。

## 单因素模型

  i i i i i i m F r E r F e      

2026-10-20 17

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 18 -->

# o 在实际使用中，影响因素为F的单因素模型也常常

# 表示为：

# 进而有

# 单因素模型

2026-10-20 18 i i i i r    F  e ( ) 0 E i e  ( , ) 0 C i ov F e 

2 F i F i   ( , ) 2   iF C i i F   ov r F   

2 2 2 2

i  i  i  F  e

2 ( , ) C i j i j F ov r r    

### ( , )0,Ci j oveeij

## 证券i的总风险由系统性风险（第一项）和非

## 系统风险（第二项）组成

## 任意两支证券的协方差由他们的贝塔值

## 决定

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 19 -->

o 在实际运用中，单因素模型中的系数αi和βi常常是 利用计量经济学方法（如OLS估计方法）估计得 到的。估计模型如下：

o 如果能够收集到证券i和影响因素F在不同时间的 相关数据，就能估计出系数αi和βi。当然，收集到 的数据越多，估计结果也就越精确。

## 单因素模型参数估计

2026-10-20 19 it i i t it r    F  e

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 20 -->

# o 对于由n只证券构成的组合P而言，当组合中每种证券

# 所占比重为wi时，有

# o 组合P的方差为：

# 证券组合的单因素模型

2026-10-20 20 1 ( ) n

P i i i i i R w   F e

     1 1 1 n n n

i i i i i i i i i w w  F we

  

##   P PFPe

2 2 2 2( ) P P F P      e 1 n

p i i i r w r



###  

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 21 -->

o 8.2 THE SINGLE-INDEXMODEL

### 单指数模型

2026-10-20 21

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 22 -->

# o 将单因素模型中的共同影响因素设定为股票市场指

# 数（如S&P500指数）收益率时，单因素模型就退化

# 为单指数模型。也就是说，每只证券的收益水平都

# 会随着整个市场上所有证券组合（即市场组合）的

# 收益率变化而变化，此时证券i的收益率可表示为：

# 单指数模型的含义

2026-10-20 22 i i i m i r    r  e

( , ) 0 COV i j e e 

( ) ( ) E i i i m r    E r 2 2 2 2 i  i  i  m  e

2 ( , ) C i j i j m ov r r     E(ei)  0 E(ei ,rm )  0

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 23 -->

o Reduces the number of inputsfor diversification。单指数模型降低了构建投资组合 时需要估计的参数的数量。

o Easier for security analyststospecialize。 单指数模型能使证券分析师更为容易地集中分析某 个或某几个影响因素。

## 单指数模型的优点

2026-10-20 23

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 24 -->

Risk Premium 风险溢价 Market Risk Premiumor IndexRisk Premium市场风险溢价或指数风险溢价

= the stock’s expected return if the market’s excess returniszero 市场超额收益为0时， ，股票的期望收益

= the component of return due to movements inthemarket index 由于市场指数变动带来的股票收益

= firm specific component, not due tomarket movements 除市场指数变动之外的企业特定因素带来的股票收益

# 单指数模型的参数估计

### The Regression Equation of the Single-Index Model。单指数模型

### 的参数估计回归方程

 i f  i i  m f  i r  r     r  r  e

i   0 m f r  r  irm rf 

i e

2026-10-20 24

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 25 -->

令: Ri = (ri - rf)

### Rm

= (rm - rf)

## 风险溢价

# 风险溢价形式的单指数模型

上式称为证券特征线（SCL，the security characteristicline) 回归方程（ regression equation ）。  i f  i i m f  i r  r     r  r  e

R i i i R m i      e

2026-10-20 25

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 26 -->

## 风险溢价形式单指数模型的期望收益和方差

### o 期望收益

### o The covariance between Rm andei iszero,then:

### 由于Rm和 ei的协方差为0，则

where 其中， i 2 m 2 is systematic variance, risk relatedtothemacro economic factor or market index.系统性方差，即与宏观经济 因素和市场指数有关的风险.

2(ei) is unsystematic variance, risk not relatedtothe macro factor or market index.非系统方差，与宏观经济因素 和市场指数无关的风险.

i 2 = total variance= Systematic +Unsystematic总方差=系统 性方差+非系统性方差.

##  

2 2 2 2 i i m i      e

2026-10-20 26 ( ) ( ) E Ri i  iE Rm

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 27 -->

# 单指数模型的风险和协方差

o Total risk = Systematic risk +Firm-specificrisk 总风险=系统性风险+特定企业风险

o Covariance = Product of betas xMarketindexrisk 协方差= β 的乘积x 市场指数风险

o Correlation = product of correlationswiththe market index 相关系数=证券与市场的相关系数的乘积   2 2 2 2 i i m i      e

###  

2 , C i j i j m ov R R    

2026-10-20 27

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 28 -->

# o 对于由n只证券构成的组合P而言，当组合中每种证券

# 所占比重为wi时，该组合P可表示为

# 证券组合的单指数模型

2026-10-20 28 1 1 1 1 ( ) n n n n

P i i i m i i i i i m i i P PmP i i i i R w   R e w w  R we Re

   

###       

2 2 2 2 ( ) P P m P      e 1 n

p i i i

### R w R

   Ri i iRm i      e

1 1 1 n n n

P i i P i i P i i i i i  w  w  e we

     ，   ，   ( ) ( ) E RP  P   P E Rm

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 29 -->

o 可见，计算一个由n只证券构成的组合P的期望收益和 标准差所需的估计量为：

n个αi、β i和ei，一个E(Rm)和σm，共计3n+2个 估计量，相比于马科维茨最优资产组合模型的 n(n+3)/2个估计量来说，大大减少了。

## 证券组合的单指数模型

2026-10-20 29

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 30 -->

## 概念检查8-1

2026-10-20 30 以下数据描述了一个由3只股票组成的证券市场，满足单 指数模型：

股票 市值 平均超额收 益率(%) 标准差 (%)

市场指数组合的标准差为25%，请问： 1. 市场指数投资组合的平均超额收益率是多少？ 2. 股票B与指数之间的协方差是多少？ 3. 股票A与股票B之间的协方差是多少？ 4. 将股票B的方差分解为市场和公司两部分。

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 31 -->

# 概念检查8-1

2026-10-20 31

### 解答：

### 1、对于该市场组合，其中的每只股票所占的比例与其

### 市值比例相同，即

3000 3000 = 47.62% 3000 1940 1360 6300 wA    

1940 = 30.79% 6300 wB  1360 = 21.59% 6300 wC 

0.4762\*10% 0.3079\*2% 0.2159\*17%9.05% Rp  wARA  wBRB  wC RC

   

### 即，市场指数投资组合的平均超额收益率为9.05%。

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 32 -->

# 概念检查8-1

2026-10-20 32

# 解答：

# 2、股票B与指数之间的协方差为：

2 2 ( , ) 0.2 \* 0.25 0.0125 C B m B m ov R R     

# 3、 股票A与股票B之间的协方差为：

## 4、 由

2 2 ( , ) 1.0 \* 0.2 \* 0.25 0.0125C A B A B m ov R R      

2 2 2 2 2 2 2 20.3 ( , ) 0.2 \* 0.25 0.0025B B B m B B BC e e e ov R R        

## 即，股票B的系统风险为0.0025，企业特定风出现为0.0875.

2 0.09 0.0025 0.0875 B  e   

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 33 -->

# 指数模型和分散化

## o 对于由n只证券构成的组合P，假设当组合中每种证券

### 所占比重为wi都相等，即wi

## =1/n，则该组合P可表示

## 为：

2026-10-20 33 1 1 1

1 1 1 1 1 ( )

1 1 1 n n n

P i i i i i m i i i i

n n n

i i m i P P mP i i i R w R R Re n n

R e Re n n n  

     

       

    

##   

##   

1 1 1 1 1 1 n n n

P i P i P i i i i e e n n n    

     ，  ， 

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 34 -->

# o Portfolio’s variance。证券组合的方差:

# 指数模型和分散化

2026-10-20 34 2 2 2 2 ( ) P P m P      e

2 2 2 2 2 2

1 1 ( ) n

P m i m i m n i      



###   

2

1 1

2 2 2 2 1 1 1 1 ( ) ( , ) ( , )

1 1 1 1 ( ) i i i n n

P P P i i i i

n n

e e e i i e Cov e e Cov e e

### n n

n n n n 

    

 

###  

  

# 

#  

2 1 2 lim ( ) lim 0 P i e

n n e n

###  

    2 2 2 lim P i m

n     

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 35 -->

2026-10-20 35

# 指数模型和分散化

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 36 -->

# 概念检查8-2

o 假设用单指数模型估计的股票A和B的超额收益如下：

2026-10-20 36 1.0% 0.9

2.0% 1.1 A m A

B m B R R e

R R e   

   

 m  20% ,  eA  30% ,  eB  10% 求：（1）每只股票的标准差以及他们之间的协方差。 （2）如果构建一个由A、B股票组成的等权重投资组合，则该投资组 合的非系统风险为多少？

解答：（1）股票A、B的标准差以及他们之间的协方差分别为： 2 2 2 2 2 2  A  0.9 \* m   eA  0.81\* 0.2  0.3  0.1224, A35%

2 2 2 2 2 2  B  1.1 \* m   eB  1.21\* 0.2  0.1  0.0584 , A24%

2 2 ( , ) 0.9 \*1.1\* 0.9 \*1.1\* 0.2 0.0396C A B m ov R R    

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 37 -->

# 概念检查8-2

2026-10-20 37

### （2）由A、B股票组成的等权重投资组合可表示为

0.5 0.5 Rp  RA  RB

2 2 2 2 ( ) P P m P      e

2 2 2 2 0 2 2 .9 1.1 ( ) ( ) \*0.2 0.04 2 2 A B P m m          

2 2 2 2 2 2 0.3 0.1 ( ) 0.025, ( ) 15.8% 2 4 A B e e P P e e          

### 由A、B股票组成的等权重投资组合的系统风险和非

### 系统风险分别为0.04和0.025。

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 38 -->

o 8.3 ESTIMATINGTHE SINGLE-INDEXMODEL

## 单指数模型的估计

2026-10-20 38

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 39 -->

# 单指数模型的估计

### o 对于单指数模型：

2026-10-20 39 Ri i iRm i      e i i m mf f

### R  r r Rrr

## 其参数估计回归方程为：

( ) ( ) ( ) Ri i i m i t     R t  e t

## 其中，Ri (t)和Rm(t)分别为证券i和市场指数在t时段

## 的超额收益率。

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 40 -->

## 单指数模型的估计

o We work with monthly observationsofrates of return for the six stocks, theS&P500 portfolio, and T-bills over theperiodApril 2001 to March 2006 (60observations).样本 选取：选取信息技术板块的惠普HP和戴尔Dell、零 售板块的塔吉特Target和沃尔玛Wlamart、能源 板块的英国是由BP和皇家荷兰壳牌Shell等六只股 票以及标准普尔500指数和国库券在2001年4月到 2006年3月期间的每月收益率作为样本，得到共 60个月的60组样本数据。

2026-10-20 40

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 41 -->

Jan. Feb. . . Dec Mean Std Dev 5.41 -3.44 . . 2.43 -.60 4.97 7.24 .93 . . 3.90 1.75 3.32 Excess Mkt. Ret. Excess HP Ret.

# 单指数模型的估计

o For Hewlett-Packard (HP)。例如，对于惠普HP股票，其 数据样本如下:

2026-10-20 41

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 42 -->

标普500指数和惠普的超额收益

2026-10-20 42

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 43 -->

R t R t e t HP  HP   HP S&P500  HP

# 散点图和惠普HP的证券特征线SCL

2026-10-20 43

## HP的证券特征线

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 44 -->

# HP证券特征线的回归估计结果

2026-10-20 44   0.0086 2.0348 & 500    

(0.8719) (7.9888)\*\*\* RHP S P HP t   R t  e t 用样本数据估计出 的Hp的证券特征线 Analysis of Variance 方差分析 乘数R表示HP股票收益率与 SP500指数收益率之间的相 关性。

df表示自由度，在本例中相 当于有2组（回归方程组和参 数组），回归方程组的自由 度为1（即组数2减去1）， 残差组的自由度为58（即样 本数60减去组数2）。 MS=SS/df 回归方程 残差 MeanSquare均方差

Ess Rss Tss 为0.0059的平方根

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 45 -->

# 对HP证券特征线的回归估计结果的解释

2026-10-20 45

# 对于HP的证券特征线:

### R t R t e t HP  HP   HP S&P500  HP

& 500 2 2 2 2 HP HP S P HP

###      e

# 式中等号右边第一项表示HP股票的

# 系统风险，第二项表示非系统风险

# 根据最小二乘法，可以得到HP股票证券特征线的参数估计值：

2 500 500 500 1 1 1 1 2 2 500 500 1 1 ( ) ( ) ( ) ( ) ( ) ˆ ( ) ( ) n n n n

SP HP SP HP SP t t t t HP n n

SP SP t t R t R t R t R t R t

n R t R t     

       

###  

 

##    

##  

500 500 1 1 1 2 2 500 500 1 1 ( ) ( ) ( ) ( ) ˆ

( ) ( ) n n n

HP SP HP SP t t t HP n n

SP SP t t n R t R t R t R t

n R t R t    

      

###  

 

##   

##  

# 使用本样本的估计结果为：

### ˆ 0.0086HP 

### ˆ 2.0348 HP 

  &500 ˆ ˆ ˆ RHP HP HP S P

### t   Rt

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 46 -->

# 对HP证券特征线的回归估计结果的解释

2026-10-20 46

## HP股票证券特征线的残差方差、参数方差估计值和t统计量为:

2

2 1 ( )

ˆ 2 HP n HP t e t

n    

##  σ2的最小二乘估计量

###  

2 2 500 2 1 ˆ 2 500 500 1 ˆ ( )

( ) HP n SP t n SP SP t R t S n R t R   

    



## 系数αHP的样本方差

## 和t统计量

###  

2 2 ˆ 2 500 500 1 ˆ

( ) HP n SP SP t S R t R  

   

## 系数βHP的样本方差和

## t统计量

ˆ ˆ ˆ HP HP HP t S    

ˆ ˆ ˆ

HP HP HP t S     ˆ 0.0099 HP S  ˆ 0.87 HP

### t

## 

ˆ 2.0348 HP S   ˆ 7.989 HP

### t



<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 47 -->

# 对HP证券特征线的回归估计结果的解释

2026-10-20 47

## HP股票证券特征线的R2估计:

  & 500 2 2 2 2 2

1 ( ) 0.7162 HP S P HP n HP e HP HP t TSS     R t R

       Total sumofsquares

###  

& 500 2 2 2

1 ˆ ( ) 0.3752 HP S P n HP HP t ESS   R t R



###     Explainedsumofsquares

##  

2 2

1 ˆ ( ) ( ) 0.3410 HP n

e HP HP t RSS  R t R t



###     Residual sumofsquares

  2 2 2 2 2 2 1 0.3752 0.5239 0.7162 HP m

HP m i ESS RSS R TSS TSS e  

         

2 2 1 60 1

- 1 (1 ) 1 (1 0.5239) 0.5157

1 60 1 1 n Adjusted R R n k             

### R2可检验模型的拟合优度，被称为可决系数，能度量因变量（HP收益率）方

### 差中能够被自变量（SP500指数收益率）解释的部分的多少。

表示SP500指数方差可以解 释HP方差的52%左右

### k为自变量个数

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 48 -->

# 对HP证券特征线的回归估计结果的解释

2026-10-20 48 RHP t

RSP500 t

##  

2

1 ( ) n

HP HP t TSS R t R

   

# 

2

1 ˆ ( ) n HP HP t ESS Rt R

  

# 

2

1 ˆ ( ) () n HP HP t RSS Rt Rt

   RHP t

RSP500 t RHP

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 49 -->

# 组合资产的超额收益

2026-10-20 49 图8.4展示了SP500指数各板 块中一对规模相同的股票 的超额额收益率情况。可 以看到，IT行业波动性最 大，其次时零售行业，最 后是能源行业。

图8.4 组合资产的超额收益

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 50 -->

2026-10-20 50

# 组合资产的超额收益

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 51 -->

o 8.4 PORTOFLIOCONSTRUCTION AND THE SINGLE-INDEXMODEL

### 投资组合构建与单指数模型

2026-10-20 51

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 52 -->

# o 对于由n只证券构成的组合P而言，当组合中每种证券

# 所占比重为wi时，该组合P可表示为

# 基于单指数模型的最优证券投资组合构建

2026-10-20 52 1 1 1 1 ( ) n n n n

P i i i m i i i i i m i i P PmP i i i i R w   R e w w  R we Re

   

###      

1 n

p i i i R w R

   Ri i iRm i      e

1 1 1 n n n

P i i P i i P i i i i i  w  w  e we

     ，   ， 

2 2 2 2 ( ) P P m P      e ( ) ( ) E RP  P   P E Rm

, 1,2, , ( )

i P P w i n P E R Max S     由

## 按照与马科维茨最优资产组合相同的

## 方法，即可求出最优风险资产组合。

## 上述方法需要求解n元二次方程组，

## 但是计算过程非常复杂，有必要寻

## 找更直观和简单的方法进行求解。

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 53 -->

## o 如果将市场指数组合M也看作是一种证券、并将其作为证券组合中的第

## n+1种证券时，可以得到新的证券组合H：

# 基于单指数模型的最优证券投资组合构建

2026-10-20 53 1 1 1

1 1 1 ' ' ' n n n

H i i i i m i i H H m H i i i R w  w  R w e   R e   

  

###       

1

1 ' n

H i i i

### R w R





###   Rn 1

###  Rm

1 1 1

1 1 1 ' ' ' n n n

H i i H i i H i i i i i  w   w  e w e   

  

###   ，   ，  

2 1 1 2 2 2 2 '2 2

1 1 ( ) ' i n n

H H m H m i i i e i i     e  w  w   

   

     

##   

1 1

1 1 ( ) ( ) ' ( ) ' n n

H H H m i i m i i i i E R   E R w  E R w   

 

###      

1 1 0 , 1 n    m  n 

## m

1 2 2 0n m  e e 

# 

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 54 -->

### o 新的证券组合H 的收益可改写为：

# 基于单指数模型的证券投资组合构建

2026-10-20 54 ' ' '

1 1 1 ' 1

1 + + ++ n n n n i H i i m m i n i m m A i i m mAAmm i i i i i i w R w R w R w R w R w wRwRwRwR w    

  

            

## 可见，最优投资组合可以由两部分组成：一部分是积极投资组合，

## 记为A，由n个证券经过严密分析后构成；另一部分是市场指数组合，

## 目的是为了进行资产分散化，称之为消极组合，记为M。

## 设定积极组合A的β值为1，则有：

1 n

A i i i R w R



###  

RA A Rm A    e

RH wA ( A Rm A )+ m m A A m A A     e w R  w   Rwe + 1 wA wm 

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 55 -->

# 基于单指数模型的证券投资组合构建

2026-10-20 55 , 1,2, , 1 2 2 2 ( ) ( )

i A H A A m H w i n H m A e E R w E R

## Max S

w       

###  

 

### 由 可得

2 2 2 2 2 2 2

2 2 2

2 2 2 2 2 2

2 2 2 3/2 2 2 2 3/2 2 ( ( )) 2

( ) ( ( )) ( ) 0 ( ) ( ) A A A

A

A A A

A A A e A m A e A A m

m A e H

A m A e

A m A e A A m A e A m A me

m A e m A e w w w E R S w

w w

w w E R w wER

w w       

 

       

          

        

2 2 0 2 2 / ( ) ( ) / A

A A m A e A e m m m w E R E R    

   

## 这是积极组合A的β值为1时的初始头寸。当引入积极组合A的真实β

## 值后，积极组合的比例头寸将进行如下调整：

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 56 -->

# 基于单指数模型的证券投资组合构建

2026-10-20 56 , 1,2, , 1 2 2 2 2 ( ) \[ ( 1) 1\] ( )

\[ ( 1) 1\] i A H A A A A m H w i n H A A m A e E R w w ER

### Max S

w w  

             

### 由 可得

2 0 \* 2 2 0 ( ) (1 ) 1 (1 )

A A m A A e m A A m A A w w E R w  

          

## 可见，投资于积极组合A的权重为wA\*

## ,投资于市场组合M的权重为wm\*。

RA A ARm A     e

( )+

( ) \[ ( 1) 1\] H A A A m A m m

A A A A m m A A A A A A mAA R w R e w R

w w w R w e w w Rwe  

      

       

0 \* \* 0 1 1 1 (1 ) A A m A A A w w w w        

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 57 -->

# 基于单指数模型的证券投资组合构建

2026-10-20 57

##  

2 2 2 2 2 2

2 2 2

2 2 2 2

2 2 4 2 2 2 2 2 2 \[ ( 1) 1\] ( )

\[ ( 1) 1\]

\[ ( 1) 1\] () ( ) (1 ) ( ) (1 )

\[ ( 1) 1\] ( ) (1 ) \[ ( ) (1 ) A

A A

A A A A A A m H A A m A e

A m A m A A m e m A A m e m A A m

A m A m A m e m A A m e m A A m w w E R S

### w w

## ER

E R E R

E R E R

###  

  

   

###  

       

###   

###  

            

###  

###   

     

       2 2

2 2 2 2 2 2

2 2 2 2 2 2 4 2

2 2 2 2 2 2 2 2 2 2 2

4 2 2 2 4 2 2 2 2 2 \]

\[( 1) ( ) (1 ) \] ( )

\[( 1) ( ) (1 ) \]

( ) ( ) ( )

( ) A

A

A A

A A

A A A A e

A m A A m e m A A m m

A A m e m A A m m A m e

A m e m A m e m m A

e m m A m e e m m e E R E R

### E R

E R E R E R

### E R



        

          

      

                  

    

          

 2

2

A A m e S  

## 

## 

## 

## 可见，持有最优权重时的积极组合对整个投资组合夏普比率的贡献取决于它的α值与

## 残差标准差的比率，该比率称为信息比率，信息比率可以度量通过证券分析获得

## 的额外收益。记

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 58 -->

# 基于单指数模型的证券投资组合构建

2026-10-20 58 A A

e

### IR

  

## 由于市场指数组合的夏普比率Sm是投资者无法改变的，所以投资者要构建使

## 夏普率最大的最优投资组合，就必须最大化积极投资组合的信息比率。

2 2 2 H m S  S  IR

1

, 1,2, , 2 2

1

1 . . 1 i A i n

i i A i w i n n e i e i n

i i w

### Max IR

w

S t w      



  

 



  1 1 1 n n n

A A A m A i i i i m i i i i i R   R e w w  R we

  

###      

## 求解如下最优化问题，即可得到使信息效率最大化的积极组合最优权重：

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 59 -->

# 基于单指数模型的证券投资组合构建

2026-10-20 59 1 2 1 2 2 2 2 1 1 2 2 1 1 1 2 2 2 2 2 2 2 2 2 1 2 1 1 ( ) \[ (1 ) \]

(1 ) e e e e w w w w

# IR

w w w w    

   

###   

###  

  

# 为了简化问题，我们先看看n=2的情况：

#  

1 2 1 2

1 2

1 2 1 2

1 2 2 2 2 2 2 2 2 2 1 2 1 1 1 1 1 2 1 1 2 2 2 2 2 1 1 1

2 2 2 2 2 2 1 1 1 2 1 2 1 1 1 1 2 2 1 1

2 2 2 2 2 1 1 2( )\[ (1 ) \] \[ (1 ) \] \[2 2(1 ) \]

\[ (1 ) \]

2\[ (1 ) \] ( )\[ (1 ) \] \[ ( ) \]\[ (1)\] 0 \[ (1 ) \] e e e e

e e

e e e e

e e IR w w w w w w

w w w

w w w w w ww

### w w

       

###  

        

###  

            

        

###  

###  

1 2 1 2 2 2 2 2 2 2 1 2 1 1 1 1 2 2 1 1 ( )\[ (1 ) \] \[ ( ) \]\[ (1 ) \] 0   w  e   w  e  w    w e   w  e 

1 2 1 1 2 2 2 2 2 2 2 2 2 2 2 1 2 1 1 2 1 1 2 1 2 1 1 1 1 2 2 1( ) ( )(1 ) ( ) (1 )( ) (1)0  w  e     w  e    w  e  w e  w  we we

2 1 2 2 1 1 1 2 (1 ) 0  w   e  w  e 

2 1 2

2 1 1 2 1 2 2 2 2 \* 1 1 \* \* 2 1 2 2 2 2 2 1 2 2 1 2 1 2 1 2 / / 1 / / / / e e e A A A

e e e e e e w w w     

                  

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 60 -->

# 基于单指数模型的证券投资组合构建

2026-10-20 60 将n=2的情况推广到一般情况，可以得到使积极组合信息效率最大化的 最优权重： 2 \* 2 1 / 1, 2, , / i

j i e Ai n j e j w i n  

      

由于积极组合在整个风险资产组合中所占的最优权重为为wA\*（还有1-wA\* 的比例投资于市场组合M，所以积极组合中各项资产在整个风险资产组合中所 占的最有权重为： 2 \* \* 2 1 / 1, 2, , / i

j i e i A n j e j w w i n  

      

在最优权重下，积极组合的信息比率为： 综合上述分析可见，基于单指数模型构建的最有投资组合的最优权重为：

0 \* \* 0 1 1 1 (1 ) A A m A A A w w w w         2 \* \* 2 1 / 1, 2, , / i

j i e i A n j e j w w i n  

      

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 61 -->

## 基于单指数模型的证券投资组合构建

2026-10-20 61 可见，在积极组合中，每只证券对积极组合信息比率的贡献都依赖于该证 券各自的信息比率。该模型揭示了信息比率在证券分析中的核心作用，某一证 券加入积极组合的正面作用是增大了组合的信息比率（即组合单位特有风险所 能获得的额外收益），负面作用是公司特有风险可能使组合风险增加。 2 2 1 2 2 2 1 1 \* 1 2 2 2 1 2 2 2 2 2 1 1 1 2 1 / /

( / )

/ i j i i i i i i j n i e n i n n i i i i j e n j i e i i n n n i e i e i i e e i i n i e j e j w IR w                                                    

需要特别指出的是，当某只证券的α值为负数时，该证券在最优风险投资 组合中的头寸应为空头（即卖空）；如果市场不允许卖空，那就应该将该证券 从最优风险投资组合中剔除，使其权重变为0。随着α非负证券的增加，积极组 合本身的分散化程度将提高，积极组合在整个风险资产组合中的权重也将增加

，市场指数消极组合的权重将减少。当且仅当所有证券的α值都为0时，积极 组合中没有证券，市场指数组合就成为了一个最优的有效投资组合。

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 62 -->

o Risk premiumon the S&P500portfolio。市场 指数组合（如标普500指数）的风险溢价。 o Estimate of the SDof theS&P500portfolio。 市场指数组合（如标普500指数）的标准差。 o n sets of estimates of 。N组如下参数

n Beta coefficient 。N只证券的β系数 n Stock residual variances。N只证券的残差方 差。 n Alpha values。N只证券的α值。 基于单指数模型构建最优投资组合需要估计的参数

2026-10-20 62

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 63 -->

o 第1步：通过证券分析，确定每只证券和市场指数组合的相关参数，如， 市场组合的风险溢价和标准差、每只证券的α值、β系数和残差方差等。 o 第2步：计算积极组合中每只证券的原始头寸。

o 第3步：调整这些原始头寸，使组合权重之和为1，即

o 第4步：计算积极组合A的α值和残差方差。

## 基于单指数模型构建最优投资组合的过程

2026-10-20 63 0 2 1, 2, , i i i e w i n     

0

0 1 1, 2, , i i n i j w w i n w     

2 2 2 1 1 , A i n n A i i e i e i i  w  w        RH wARA+wmRm

1 n A i i i RwR   i i i miRRe

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 64 -->

## o 第5步：计算积极组合A的原始头寸。

## o 第6步：计算积极组合A的β值。

## o 第7步：调整积极组合A的原始头寸。

## o 第8步：计算最优风险资产组合的权重。

## o 第9步：计算最优风险资产组合的风险溢价和方差。

# 基于单指数模型构建最优投资组合的过程

2026-10-20 64 1 n

A i i i  w 



###  

2 0 2 / ( ) / A Ae A m m w E R    

0 \* 0 1 (1 ) A A A A w w  w   

\* \* 1, 2, , wi wAwi  i   n \* \* 1 wm   wA

\* \* \* ( ) \[ \] E RH  wA A  wA A  wm R m 2 \* \* 2 2 \* 2\[ \] ( H A A m m AA  w   wwe )

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 65 -->

o 1. Macroeconomic analysis isusedto estimate the risk premiumandriskofthe market index。宏观经济分析：用于估计市场指 数的风险和风险溢价。 o 2. Statistical analysis is usedtoestimate the beta coefficients of all securitiesand their residual variances, 。统计分析：用 于估计所有证券的β系数和残差，常用计量经济模 型进行估算。 n Developed fromsecurity analysis从证券分析中得 到估计参数。   2 i  e 基于单指数模型构建最优投资组合的重要步骤：α 值和证券分析

2026-10-20 65

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 66 -->

o 3. The portfolio manager uses theestimatesfor the market-index risk premiumandthebeta coefficient of a security to establishtheexpected return of that security absent anycontribution from security analysis. The market-driven expected return is conditional oninformation common to all securities。证券组合管理者运用市场 指数的风险溢价和单只证券的β系数计算出不进行特定 证券分析时该证券的期望收益。以市场为基础的期望收 益是基于所有证券的共同信息，没有特定的企业信息。 即

2026-10-20 66 ( ) iE Rm

### 基于单指数模型构建最优投资组合的重要步骤：α

### 值和证券分析

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 67 -->

o 4.Security-specific expected returnforecastsare derived from various security-valuationmodels。 特定证券的期望收益预期来源于不同的证券估值模型。

n The alpha value distills the incremental risk premium attributable to privateinformation。 α值代表来源企业私有信息的增量风险溢价。 n Helps determine whether securityisagoodor bad buy。 有助于决定证券是否值得购买。

2026-10-20 67 ( ) ( ) i  E Ri  iE Rm

注意：证券i的预期收益E(Ri)是证券分析师通过严密分析估算出来的。

### 基于单指数模型构建最优投资组合的重要步骤：α

### 值和证券分析

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 68 -->

o Maximize the Sharperatio最大化夏 普比率 n Expected return, SD, andSharperatio 期望收益、标准差和夏普比率:

2026-10-20 68 基于单指数模型构建最优投资组合的重要步骤：α 值和证券分析

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 69 -->

2026-10-20 69

### 基于单指数模型构建最优投资组合的例子

表8-5 基于 单指数模型和 全协方差模型 的最优投资组 合比较

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 70 -->

o 8.5 指数模型在组合管理中的实 际应用

2026-10-20 70

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 71 -->

# 指数模型比全协方差模型差吗

o Full Markowitz model may be better inprinciple, but。从理论上说，马科维茨模型更好，但是 n Using the full-covariance matrixinvokesestimation risk of thousands of terms. 运用全协方差矩阵需要估计 数以千计的风险值，估计使存在误差的。 n Cumulative errors may result inaportfoliothatis actually inferior to that derivedfromthesingle index model. 太多的估计误差积累对投资组合的影响可能 使其实际上劣于单指数模型推导出来的投资组合。 n The single-index model is practical and decentralizes macro and securityanalysis.单指数模 型的实际好处是分解了宏观分析和证券分析。

2026-10-20 71

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 72 -->

# 指数模型的行业版本

o Use 60 most recent monthsof pricedata采 用6 0个月每月的观测值来计算回归参数 o Use S&P 500 as proxy for M。用标普500指 数代表市场资产组合。 o Compute total returns that ignore dividends 。计算总收益时忽略股利分配。 o Estimate index model without excess returns: 估计指数模型时，并非采用超额收益 \* r a br e   m 

2026-10-20 72

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 73 -->

o 由于以下原因，调整β值: n The average beta over all securitiesis1. Thus, our best forecast of thebetawould be that it is 1. 所有证券的平均β值是1，因 此，β值最好的预测值就是其等于1，接近市场 指数组合的β值。 n Also, firms may becomemore“typical”as they age, causing their betastoapproach 1. 当公司变得越来越典型，其值越趋向于1

## 指数模型的行业版本

2026-10-20 73

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 74 -->

# 行业β值和调整因素

2026-10-20 74 表8-7 行业 beta值与调整 因子

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

