/**
 * 通用类型定义 - API 响应、分页参数
 * @module types/common
 */

/**
 * 通用 API 响应
 * @template T
 * @typedef {Object} ApiResponse
 * @property {number} code - 状态码 200=成功
 * @property {T} data - 响应数据
 * @property {string} [msg] - 提示消息
 */

/**
 * 分页请求参数
 * @typedef {Object} PageParams
 * @property {number} page - 页码
 * @property {number} size - 每页条数
 * @property {string} [keyword] - 搜索关键词
 * @property {string} [status] - 状态筛选
 * @property {string} [category] - 分类筛选
 */

/**
 * 分页响应
 * @template T
 * @typedef {Object} PageResult
 * @property {T[]} list - 数据列表
 * @property {number} page - 当前页码
 * @property {number} size - 每页条数
 * @property {number} total - 总条数
 * @property {number} totalPages - 总页数
 */

export default {}