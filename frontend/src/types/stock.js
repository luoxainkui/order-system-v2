/**
 * 库存类型定义
 * @module types/stock
 */

/**
 * 库存水位枚举
 * @typedef {'critical'|'low'|'normal'|'sufficient'} StockLevel
 */

/**
 * 库存实体
 * @typedef {Object} Stock
 * @property {number} id - 商品ID
 * @property {string} productName - 商品名称
 * @property {string} sku - SKU编号
 * @property {string} productNo - 商品编号
 * @property {string} category - 分类
 * @property {number} price - 单价
 * @property {number} currentStock - 当前库存
 * @property {number} safeStock - 安全库存
 * @property {number} soldCount - 累计销量
 * @property {string} unit - 单位
 * @property {StockLevel} stockLevel - 库存水位
 * @property {string} lastInTime - 最后入库时间
 * @property {string} lastOutTime - 最后出库时间
 * @property {string} updatedAt - 更新时间
 */

/**
 * 更新库存表单
 * @typedef {Object} StockForm
 * @property {number} [currentStock] - 当前库存
 * @property {number} [safeStock] - 安全库存
 * @property {number} [price] - 单价
 */

export default {}