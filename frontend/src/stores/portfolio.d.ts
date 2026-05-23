import type { AssetConfig, Holding, PortfolioStatus, GridStrategy, RebalanceOperation } from '../types';
export declare const usePortfolioStore: import("pinia").StoreDefinition<"portfolio", Pick<{
    assetConfigs: import("vue").Ref<{
        code: string;
        name: string;
        targetWeight: number;
        minWeight: number;
        maxWeight: number;
        category: string;
        description: string;
    }[], AssetConfig[] | {
        code: string;
        name: string;
        targetWeight: number;
        minWeight: number;
        maxWeight: number;
        category: string;
        description: string;
    }[]>;
    holdings: import("vue").Ref<{
        code: string;
        name: string;
        currentWeight: number;
        targetWeight: number;
        deviation: number;
        marketValue: number;
        quantity: number;
        price: number;
        isOutOfRange: boolean;
    }[], Holding[] | {
        code: string;
        name: string;
        currentWeight: number;
        targetWeight: number;
        deviation: number;
        marketValue: number;
        quantity: number;
        price: number;
        isOutOfRange: boolean;
    }[]>;
    portfolioStatus: import("vue").Ref<{
        totalAssets: number;
        cashBalance: number;
        investmentAmount: number;
        nextRebalanceDate: string;
        rebalanceType: "threshold" | "quarterly" | "annual";
    }, PortfolioStatus | {
        totalAssets: number;
        cashBalance: number;
        investmentAmount: number;
        nextRebalanceDate: string;
        rebalanceType: "threshold" | "quarterly" | "annual";
    }>;
    gridStrategy: import("vue").Ref<{
        targetETF: string;
        gridLevels: number;
        priceRange: number;
        perGridAmount: number;
        currentGrid: number;
        status: "running" | "broken" | "pending";
        startDate: string;
        totalProfit: number;
    }, GridStrategy | {
        targetETF: string;
        gridLevels: number;
        priceRange: number;
        perGridAmount: number;
        currentGrid: number;
        status: "running" | "broken" | "pending";
        startDate: string;
        totalProfit: number;
    }>;
    rebalanceOperations: import("vue").Ref<{
        code: string;
        name: string;
        operation: "buy" | "sell";
        amount: number;
        quantity: number;
        currentWeight: number;
        targetWeight: number;
        deviation: number;
    }[], RebalanceOperation[] | {
        code: string;
        name: string;
        operation: "buy" | "sell";
        amount: number;
        quantity: number;
        currentWeight: number;
        targetWeight: number;
        deviation: number;
    }[]>;
    fetchAssetConfigs: () => Promise<void>;
    fetchHoldings: () => Promise<void>;
    fetchPortfolioStatus: () => Promise<void>;
    fetchGridStrategy: () => Promise<void>;
    executeRebalance: (rebalanceType: string) => Promise<void>;
    initializeData: () => Promise<void>;
}, "assetConfigs" | "holdings" | "portfolioStatus" | "gridStrategy" | "rebalanceOperations">, Pick<{
    assetConfigs: import("vue").Ref<{
        code: string;
        name: string;
        targetWeight: number;
        minWeight: number;
        maxWeight: number;
        category: string;
        description: string;
    }[], AssetConfig[] | {
        code: string;
        name: string;
        targetWeight: number;
        minWeight: number;
        maxWeight: number;
        category: string;
        description: string;
    }[]>;
    holdings: import("vue").Ref<{
        code: string;
        name: string;
        currentWeight: number;
        targetWeight: number;
        deviation: number;
        marketValue: number;
        quantity: number;
        price: number;
        isOutOfRange: boolean;
    }[], Holding[] | {
        code: string;
        name: string;
        currentWeight: number;
        targetWeight: number;
        deviation: number;
        marketValue: number;
        quantity: number;
        price: number;
        isOutOfRange: boolean;
    }[]>;
    portfolioStatus: import("vue").Ref<{
        totalAssets: number;
        cashBalance: number;
        investmentAmount: number;
        nextRebalanceDate: string;
        rebalanceType: "threshold" | "quarterly" | "annual";
    }, PortfolioStatus | {
        totalAssets: number;
        cashBalance: number;
        investmentAmount: number;
        nextRebalanceDate: string;
        rebalanceType: "threshold" | "quarterly" | "annual";
    }>;
    gridStrategy: import("vue").Ref<{
        targetETF: string;
        gridLevels: number;
        priceRange: number;
        perGridAmount: number;
        currentGrid: number;
        status: "running" | "broken" | "pending";
        startDate: string;
        totalProfit: number;
    }, GridStrategy | {
        targetETF: string;
        gridLevels: number;
        priceRange: number;
        perGridAmount: number;
        currentGrid: number;
        status: "running" | "broken" | "pending";
        startDate: string;
        totalProfit: number;
    }>;
    rebalanceOperations: import("vue").Ref<{
        code: string;
        name: string;
        operation: "buy" | "sell";
        amount: number;
        quantity: number;
        currentWeight: number;
        targetWeight: number;
        deviation: number;
    }[], RebalanceOperation[] | {
        code: string;
        name: string;
        operation: "buy" | "sell";
        amount: number;
        quantity: number;
        currentWeight: number;
        targetWeight: number;
        deviation: number;
    }[]>;
    fetchAssetConfigs: () => Promise<void>;
    fetchHoldings: () => Promise<void>;
    fetchPortfolioStatus: () => Promise<void>;
    fetchGridStrategy: () => Promise<void>;
    executeRebalance: (rebalanceType: string) => Promise<void>;
    initializeData: () => Promise<void>;
}, never>, Pick<{
    assetConfigs: import("vue").Ref<{
        code: string;
        name: string;
        targetWeight: number;
        minWeight: number;
        maxWeight: number;
        category: string;
        description: string;
    }[], AssetConfig[] | {
        code: string;
        name: string;
        targetWeight: number;
        minWeight: number;
        maxWeight: number;
        category: string;
        description: string;
    }[]>;
    holdings: import("vue").Ref<{
        code: string;
        name: string;
        currentWeight: number;
        targetWeight: number;
        deviation: number;
        marketValue: number;
        quantity: number;
        price: number;
        isOutOfRange: boolean;
    }[], Holding[] | {
        code: string;
        name: string;
        currentWeight: number;
        targetWeight: number;
        deviation: number;
        marketValue: number;
        quantity: number;
        price: number;
        isOutOfRange: boolean;
    }[]>;
    portfolioStatus: import("vue").Ref<{
        totalAssets: number;
        cashBalance: number;
        investmentAmount: number;
        nextRebalanceDate: string;
        rebalanceType: "threshold" | "quarterly" | "annual";
    }, PortfolioStatus | {
        totalAssets: number;
        cashBalance: number;
        investmentAmount: number;
        nextRebalanceDate: string;
        rebalanceType: "threshold" | "quarterly" | "annual";
    }>;
    gridStrategy: import("vue").Ref<{
        targetETF: string;
        gridLevels: number;
        priceRange: number;
        perGridAmount: number;
        currentGrid: number;
        status: "running" | "broken" | "pending";
        startDate: string;
        totalProfit: number;
    }, GridStrategy | {
        targetETF: string;
        gridLevels: number;
        priceRange: number;
        perGridAmount: number;
        currentGrid: number;
        status: "running" | "broken" | "pending";
        startDate: string;
        totalProfit: number;
    }>;
    rebalanceOperations: import("vue").Ref<{
        code: string;
        name: string;
        operation: "buy" | "sell";
        amount: number;
        quantity: number;
        currentWeight: number;
        targetWeight: number;
        deviation: number;
    }[], RebalanceOperation[] | {
        code: string;
        name: string;
        operation: "buy" | "sell";
        amount: number;
        quantity: number;
        currentWeight: number;
        targetWeight: number;
        deviation: number;
    }[]>;
    fetchAssetConfigs: () => Promise<void>;
    fetchHoldings: () => Promise<void>;
    fetchPortfolioStatus: () => Promise<void>;
    fetchGridStrategy: () => Promise<void>;
    executeRebalance: (rebalanceType: string) => Promise<void>;
    initializeData: () => Promise<void>;
}, "fetchAssetConfigs" | "fetchHoldings" | "fetchPortfolioStatus" | "fetchGridStrategy" | "executeRebalance" | "initializeData">>;
