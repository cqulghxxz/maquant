interface DeviationItem {
    etfCode: string;
    etfName: string;
    currentWeight: number;
    targetWeight: number;
    minWeight: number;
    maxWeight: number;
    deviation: number;
}
interface Props {
    data: DeviationItem[];
}
declare const _default: import("vue").DefineComponent<Props, {}, {}, {}, {}, import("vue").ComponentOptionsMixin, import("vue").ComponentOptionsMixin, {
    rebalance: (...args: any[]) => void;
}, string, import("vue").PublicProps, Readonly<Props> & Readonly<{
    onRebalance?: ((...args: any[]) => any) | undefined;
}>, {}, {}, {}, {}, string, import("vue").ComponentProvideOptions, false, {}, any>;
export default _default;
