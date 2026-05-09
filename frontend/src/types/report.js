/**
 * 销售报表类型定义
 * @module types/report
 */

/**
 * 图表数据
 * @typedef {Object} ChartData
 * @property {string[]} dates - 日期标签
 * @property {number[]} values - 数值
 */

/**
 * 分类图表
 * @typedef {Object} CategoryChart
 * @property {string[]} names - 分类名称
 * @property {number[]} values - 分类数值
 */

/**
 * 销售报表实体
 * @typedef {Object} SalesReport
 * @property {number} totalRevenue - 总收入
 * @property {number} totalOrders - 总订单数
 * @property {number} avgOrderValue - 平均客单价
 * @property {number} growthRate - 增长率(%)
 * @property {ChartData} revenueChart - 收入趋势图
 * @property {CategoryChart} categoryChart - 分类占比图
 * @property {import('./order').Order[]} recentOrders - 最近订单
 */

export default {}