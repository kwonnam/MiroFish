import axios from 'axios'

// axios 인스턴스 생성
const service = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:5001',
  timeout: 300000, // 5분 타임아웃 (처리가 오래 걸릴 수 있음)
  headers: {
    'Content-Type': 'application/json'
  }
})

// 요청 인터셉터
service.interceptors.request.use(
  config => {
    return config
  },
  error => {
    console.error('요청 오류:', error)
    return Promise.reject(error)
  }
)

// 응답 인터셉터
service.interceptors.response.use(
  response => {
    const res = response.data
    
    // API가 success=false를 반환하면 예외로 처리
    if (!res.success && res.success !== undefined) {
      console.error('API 오류:', res.error || res.message || '알 수 없는 오류')
      return Promise.reject(new Error(res.error || res.message || '오류가 발생했습니다'))
    }
    
    return res
  },
  error => {
    console.error('응답 오류:', error)
    
    // 타임아웃 처리
    if (error.code === 'ECONNABORTED' && error.message.includes('timeout')) {
      console.error('요청 시간이 초과되었습니다')
    }
    
    // 네트워크 오류 처리
    if (error.message === 'Network Error') {
      console.error('네트워크 오류가 발생했습니다. 연결 상태를 확인해 주세요')
    }
    
    return Promise.reject(error)
  }
)

// 재시도 지원 요청 함수
export const requestWithRetry = async (requestFn, maxRetries = 3, delay = 1000) => {
  for (let i = 0; i < maxRetries; i++) {
    try {
      return await requestFn()
    } catch (error) {
      if (i === maxRetries - 1) throw error
      
      console.warn(`요청이 실패해 다시 시도합니다 (${i + 1}/${maxRetries})...`)
      await new Promise(resolve => setTimeout(resolve, delay * Math.pow(2, i)))
    }
  }
}

export default service
