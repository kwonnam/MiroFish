/**
 * 临时存储待上传的文件和需求
 * 用于首页点击启动引擎后立即跳转，在Process页面再进行API调用
 */
import { reactive } from 'vue'

const state = reactive({
  files: [],
  serverFilePaths: [],   // 서버에 이미 저장된 파일 경로 (자동 조사 결과 등)
  simulationRequirement: '',
  isPending: false,
  // Financial Workbench 확장
  analysisMode: 'parallel',
  analysisQuestion: '',
  selectedPerspective: '',
  audienceScope: 'non_personalized',
  confidentialityMode: 'stateless_cloud',
  citationPolicyAck: false,
})

export function setPendingUpload(files, requirement, options = {}) {
  state.files = files
  state.serverFilePaths = options.serverFilePaths || []
  state.simulationRequirement = requirement
  state.isPending = true
  // Financial Workbench 확장 필드
  state.analysisMode = options.analysisMode || 'parallel'
  state.analysisQuestion = options.analysisQuestion || ''
  state.selectedPerspective = options.selectedPerspective || ''
  state.audienceScope = options.audienceScope || 'non_personalized'
  state.confidentialityMode = options.confidentialityMode || 'stateless_cloud'
  state.citationPolicyAck = options.citationPolicyAck || false
}

export function getPendingUpload() {
  return {
    files: state.files,
    serverFilePaths: state.serverFilePaths,
    simulationRequirement: state.simulationRequirement,
    isPending: state.isPending,
    analysisMode: state.analysisMode,
    analysisQuestion: state.analysisQuestion,
    selectedPerspective: state.selectedPerspective,
    audienceScope: state.audienceScope,
    confidentialityMode: state.confidentialityMode,
    citationPolicyAck: state.citationPolicyAck,
  }
}

export function clearPendingUpload() {
  state.files = []
  state.serverFilePaths = []
  state.simulationRequirement = ''
  state.isPending = false
  state.analysisMode = 'parallel'
  state.analysisQuestion = ''
  state.selectedPerspective = ''
  state.audienceScope = 'non_personalized'
  state.confidentialityMode = 'stateless_cloud'
  state.citationPolicyAck = false
}

export default state
