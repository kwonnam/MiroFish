import service from './index'

export function startResearch(topic, extraQueries = []) {
  return service({
    url: '/api/research/start',
    method: 'post',
    data: { topic, extra_queries: extraQueries }
  })
}

export function getResearchStatus(taskId) {
  return service({
    url: `/api/research/status/${taskId}`,
    method: 'get'
  })
}
