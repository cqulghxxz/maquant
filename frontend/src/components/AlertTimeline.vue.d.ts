interface Alert {
    id: number;
    title: string;
    description: string;
    level: string;
    timestamp: string;
    read: boolean;
}
interface Props {
    alerts: Alert[];
}
declare const _default: import("vue").DefineComponent<Props, {}, {}, {}, {}, import("vue").ComponentOptionsMixin, import("vue").ComponentOptionsMixin, {
    view: (...args: any[]) => void;
    markRead: (...args: any[]) => void;
}, string, import("vue").PublicProps, Readonly<Props> & Readonly<{
    onView?: ((...args: any[]) => any) | undefined;
    onMarkRead?: ((...args: any[]) => any) | undefined;
}>, {}, {}, {}, {}, string, import("vue").ComponentProvideOptions, false, {}, any>;
export default _default;
