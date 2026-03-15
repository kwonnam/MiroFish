/**
 * Financial Workbench 사용자 노출 용어 중앙 관리
 * 모든 워크벤치 관련 UI 문구는 여기서만 관리한다.
 */
export const COPY = {
  analysisQuestion:    '검증 질문',
  perspective:         '검토 관점',
  contrarian:          '반증 시나리오',
  evidence:            '근거 및 출처',
  summary:             '판단 요약',
  conflictPoints:      '핵심 쟁점',
  badgeFallback:       '추가 검토 권장',
  badgeConflict:       '주요 쟁점',
  emptyConflict:       '분석 가능한 의견 분기점이 없습니다.',
}

/**
 * 검토 관점 preset 목록
 */
export const PERSPECTIVES = [
  { id: 'bullish',    label: '강세 검토',  desc: '상승 근거 우선 분석' },
  { id: 'bearish',    label: '약세 검토',  desc: '하락 리스크 우선 분석' },
  { id: 'contrarian', label: '반증 우선',  desc: '주류 견해의 취약점 분석' },
]

/**
 * NDA 결정 전 placeholder — env var로 오버라이드 가능
 */
export const CONFIDENTIALITY_NOTICE =
  import.meta.env.VITE_CONFIDENTIALITY_NOTICE
  ?? '처리 방식은 시스템 설정에 따라 결정됩니다.'
