// 资产配置类型 - 基于A1投资宪法第三章
export interface AssetConfig {
  code: string;
  name: string;
  targetWeight: number; // 目标权重 0-1
  minWeight: number;   // 最小权重 0-1
  maxWeight: number;   // 最大权重 0-1
  category: string;    // 资产类别
  description: string; // 角色与说明
}

// 持仓信息
export interface Holding {
  code: string;
  name: string;
  currentWeight: number; // 当前权重 0-1
  targetWeight: number;  // 目标权重 0-1
  deviation: number;     // 偏离百分比
  marketValue: number;   // 市值
  quantity: number;      // 持仓数量
  price: number;        // 当前价格
  isOutOfRange: boolean; // 是否超出容忍区间
}

// 投资组合状态 - 基于A1投资宪法第四章
export interface PortfolioStatus {
  totalAssets: number;      // 总资产
  cashBalance: number;      // 现金余额
  investmentAmount: number; // 当期投入资金
  nextRebalanceDate: string; // 下次再平衡日期
  rebalanceType: 'threshold' | 'quarterly' | 'annual'; // 再平衡类型
}

// 网格策略信息 - 基于A2网格投资策略
export interface GridStrategy {
  targetETF: string;     // 网格标的ETF
  gridLevels: number;    // 网格层级数
  priceRange: number;    // 价格区间百分比
  perGridAmount: number; // 每格金额
  currentGrid: number;   // 当前网格层级
  status: 'running' | 'broken' | 'pending'; // 网格状态
  startDate: string;     // 开始日期
  totalProfit: number;   // 累计收益
}

// 再平衡操作
export interface RebalanceOperation {
  code: string;
  name: string;
  operation: 'buy' | 'sell'; // 操作类型
  amount: number;           // 操作金额
  quantity: number;         // 操作数量
  currentWeight: number;    // 当前权重
  targetWeight: number;     // 目标权重
  deviation: number;        // 偏离程度
}

// 交易历史记录
export interface TradeRecord {
  id: string;
  date: string;
  code: string;
  name: string;
  operation: 'buy' | 'sell';
  quantity: number;
  price: number;
  amount: number;
  type: 'rebalance' | 'grid' | 'manual'; // 交易类型
}

// 系统配置
export interface SystemConfig {
  initialCapital: number;    // 初始资金
  annualInvestment: number;  // 年度定投
  quarterlyInvestment: number; // 季度定投
  investmentDuration: number; // 投资期限(年)
  gridMaxRatio: number;      // 网格最大比例
}

// API响应类型
export interface ApiResponse<T> {
  success: boolean;
  data: T;
  message?: string;
}

// 错误类型
export interface ApiError {
  code: string;
  message: string;
  details?: any;
}