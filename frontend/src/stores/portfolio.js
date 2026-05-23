import { defineStore } from 'pinia';
import { ref } from 'vue';
export const usePortfolioStore = defineStore('portfolio', () => {
    // 状态定义
    const assetConfigs = ref([
        {
            code: '510330.XSHG',
            name: '沪深300ETF',
            targetWeight: 0.30,
            minWeight: 0.25,
            maxWeight: 0.35,
            category: '大盘价值',
            description: '组合压舱石，大盘价值'
        },
        {
            code: '159915.XSHE',
            name: '创业板ETF',
            targetWeight: 0.20,
            minWeight: 0.14,
            maxWeight: 0.26,
            category: '小盘创新',
            description: '核心进攻点，小盘创新'
        },
        {
            code: '510500.XSHG',
            name: '中证500ETF',
            targetWeight: 0.15,
            minWeight: 0.10,
            maxWeight: 0.20,
            category: '中盘成长',
            description: '成长性补充，中盘成长'
        },
        {
            code: '513100.XSHG',
            name: '纳指ETF',
            targetWeight: 0.15,
            minWeight: 0.09,
            maxWeight: 0.21,
            category: '全球科技',
            description: '全球科技龙头，分散风险'
        },
        {
            code: '159920.XSHE',
            name: '恒生ETF',
            targetWeight: 0.10,
            minWeight: 0.05,
            maxWeight: 0.15,
            category: '离岸中国',
            description: '离岸中国，估值洼地'
        },
        {
            code: '511260.XSHG',
            name: '国债ETF/现金',
            targetWeight: 0.10,
            minWeight: 0.07,
            maxWeight: 0.13,
            category: '稳定器',
            description: '组合稳定器与流动性来源'
        }
    ]);
    const holdings = ref([]);
    const portfolioStatus = ref({
        totalAssets: 0,
        cashBalance: 0,
        investmentAmount: 0,
        nextRebalanceDate: '',
        rebalanceType: 'quarterly'
    });
    const gridStrategy = ref({
        targetETF: '159915.XSHE',
        gridLevels: 7,
        priceRange: 15,
        perGridAmount: 1500,
        currentGrid: 0,
        status: 'pending',
        startDate: '2024-01-01',
        totalProfit: 0
    });
    const rebalanceOperations = ref([]);
    // API方法
    const fetchAssetConfigs = async () => {
        // 模拟API调用
        await new Promise(resolve => setTimeout(resolve, 500));
        // 实际项目中这里会调用后端API
    };
    const fetchHoldings = async () => {
        // 模拟API调用
        await new Promise(resolve => setTimeout(resolve, 500));
        // 模拟持仓数据
        holdings.value = assetConfigs.value.map(config => {
            const currentWeight = config.targetWeight + (Math.random() - 0.5) * 0.05;
            const marketValue = 300000 * currentWeight;
            const price = marketValue / 10000;
            const deviation = (currentWeight - config.targetWeight) * 100;
            return {
                code: config.code,
                name: config.name,
                currentWeight,
                targetWeight: config.targetWeight,
                deviation,
                marketValue,
                quantity: Math.round(marketValue / price),
                price,
                isOutOfRange: currentWeight < config.minWeight || currentWeight > config.maxWeight
            };
        });
    };
    const fetchPortfolioStatus = async () => {
        // 模拟API调用
        await new Promise(resolve => setTimeout(resolve, 300));
        // 计算总资产
        const totalAssets = holdings.value.reduce((sum, h) => sum + h.marketValue, 0);
        const cashBalance = totalAssets * 0.1; // 假设现金占10%
        // 设置下次再平衡日期
        const today = new Date();
        const nextRebalance = new Date(today);
        nextRebalance.setMonth(today.getMonth() + 1);
        nextRebalance.setDate(1);
        portfolioStatus.value = {
            totalAssets: totalAssets + cashBalance,
            cashBalance,
            investmentAmount: 7500,
            nextRebalanceDate: nextRebalance.toISOString().split('T')[0],
            rebalanceType: 'quarterly'
        };
    };
    const fetchGridStrategy = async () => {
        // 模拟API调用
        await new Promise(resolve => setTimeout(resolve, 300));
        // 模拟网格策略数据
        gridStrategy.value = {
            targetETF: '159915.XSHE',
            gridLevels: 7,
            priceRange: 15,
            perGridAmount: 1500,
            currentGrid: Math.floor(Math.random() * 7),
            status: Math.random() > 0.5 ? 'running' : 'pending',
            startDate: '2024-01-01',
            totalProfit: Math.random() * 5000 - 1000
        };
    };
    const executeRebalance = async (rebalanceType) => {
        // 模拟再平衡计算
        await new Promise(resolve => setTimeout(resolve, 1000));
        // 生成再平衡操作清单
        rebalanceOperations.value = holdings.value
            .filter(h => Math.abs(h.deviation) > 2) // 只处理偏离较大的资产
            .map(h => ({
            code: h.code,
            name: h.name,
            operation: h.deviation > 0 ? 'sell' : 'buy',
            amount: Math.abs(h.deviation) * portfolioStatus.value.totalAssets / 100,
            quantity: Math.round(Math.abs(h.deviation) * portfolioStatus.value.totalAssets / 100 / h.price),
            currentWeight: h.currentWeight,
            targetWeight: h.targetWeight,
            deviation: h.deviation
        }));
    };
    // 初始化数据
    const initializeData = async () => {
        await Promise.all([
            fetchHoldings(),
            fetchPortfolioStatus(),
            fetchGridStrategy()
        ]);
    };
    return {
        // 状态
        assetConfigs,
        holdings,
        portfolioStatus,
        gridStrategy,
        rebalanceOperations,
        // 方法
        fetchAssetConfigs,
        fetchHoldings,
        fetchPortfolioStatus,
        fetchGridStrategy,
        executeRebalance,
        initializeData
    };
});
