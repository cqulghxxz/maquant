export interface AssetConfig {
    code: string;
    name: string;
    targetWeight: number;
    minWeight: number;
    maxWeight: number;
    category: string;
    description: string;
}
export interface Holding {
    code: string;
    name: string;
    currentWeight: number;
    targetWeight: number;
    deviation: number;
    marketValue: number;
    quantity: number;
    price: number;
    isOutOfRange: boolean;
}
export interface PortfolioStatus {
    totalAssets: number;
    cashBalance: number;
    investmentAmount: number;
    nextRebalanceDate: string;
    rebalanceType: 'threshold' | 'quarterly' | 'annual';
}
export interface GridStrategy {
    targetETF: string;
    gridLevels: number;
    priceRange: number;
    perGridAmount: number;
    currentGrid: number;
    status: 'running' | 'broken' | 'pending';
    startDate: string;
    totalProfit: number;
}
export interface RebalanceOperation {
    code: string;
    name: string;
    operation: 'buy' | 'sell';
    amount: number;
    quantity: number;
    currentWeight: number;
    targetWeight: number;
    deviation: number;
}
export interface TradeRecord {
    id: string;
    date: string;
    code: string;
    name: string;
    operation: 'buy' | 'sell';
    quantity: number;
    price: number;
    amount: number;
    type: 'rebalance' | 'grid' | 'manual';
}
export interface SystemConfig {
    initialCapital: number;
    annualInvestment: number;
    quarterlyInvestment: number;
    investmentDuration: number;
    gridMaxRatio: number;
}
export interface ApiResponse<T> {
    success: boolean;
    data: T;
    message?: string;
}
export interface ApiError {
    code: string;
    message: string;
    details?: any;
}
