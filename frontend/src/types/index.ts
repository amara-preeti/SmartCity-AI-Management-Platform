// ============================================================
// User & Auth Types
// ============================================================

export type UserRole = 'citizen' | 'admin' | 'officer' | 'emergency';

export interface User {
  id: string;
  email: string;
  full_name?: string;
  firstName?: string;
  lastName?: string;
  role: UserRole;
  departmentId?: string;
  departmentName?: string;
  phone?: string;
  avatar?: string;
  isActive?: boolean;
  is_active?: boolean;
  is_verified?: boolean;
  createdAt?: string;
  updatedAt?: string;
}

export interface AuthState {
  user: User | null;
  accessToken: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterData {
  email: string;
  password: string;
  firstName: string;
  lastName: string;
  role: UserRole;
  phone?: string;
}

export interface AuthTokens {
  access: string;
  refresh: string;
}

export interface AuthResponse {
  user: User;
  tokens: AuthTokens;
}

// ============================================================
// Complaint Types
// ============================================================

export type ComplaintStatus =
  | 'pending'
  | 'under_review'
  | 'in_progress'
  | 'resolved'
  | 'closed'
  | 'rejected';

export type ComplaintCategory =
  | 'road_damage'
  | 'water_supply'
  | 'electricity'
  | 'garbage'
  | 'sewage'
  | 'street_light'
  | 'noise_pollution'
  | 'illegal_construction'
  | 'encroachment'
  | 'other';

export type ComplaintPriority = 'low' | 'medium' | 'high' | 'critical';

export interface ComplaintLocation {
  latitude: number;
  longitude: number;
  address: string;
  ward?: string;
  zone?: string;
}

export interface ComplaintAttachment {
  id: string;
  filename: string;
  url: string;
  mimeType: string;
  size: number;
}

export interface ComplaintComment {
  id: string;
  complaintId: string;
  userId: string;
  userName: string;
  userRole: UserRole;
  content: string;
  isInternal: boolean;
  createdAt: string;
}

export interface ComplaintStatusHistory {
  id: string;
  status: ComplaintStatus;
  comment?: string;
  changedBy: string;
  changedAt: string;
}

export interface Complaint {
  id: string;
  ticketNumber: string;
  title: string;
  description: string;
  category: ComplaintCategory;
  priority: ComplaintPriority;
  status: ComplaintStatus;
  location: ComplaintLocation;
  attachments: ComplaintAttachment[];
  comments: ComplaintComment[];
  statusHistory: ComplaintStatusHistory[];
  submittedBy: string;
  submittedByName: string;
  assignedTo?: string;
  assignedToName?: string;
  departmentId?: string;
  departmentName?: string;
  aiSuggestion?: string;
  estimatedResolutionDate?: string;
  resolvedAt?: string;
  createdAt: string;
  updatedAt: string;
}

export interface CreateComplaintData {
  title: string;
  description: string;
  category: ComplaintCategory;
  priority: ComplaintPriority;
  location: ComplaintLocation;
  attachments?: File[];
}

// ============================================================
// Traffic Types
// ============================================================

export type TrafficLevel = 'low' | 'moderate' | 'high' | 'severe';

export interface TrafficObservation {
  id: string;
  location: {
    latitude: number;
    longitude: number;
    roadName: string;
    zone: string;
  };
  vehicleCount: number;
  averageSpeed: number;
  congestionLevel: TrafficLevel;
  timestamp: string;
}

export interface TrafficAlert {
  id: string;
  type: 'accident' | 'congestion' | 'roadwork' | 'event' | 'weather';
  severity: 'low' | 'medium' | 'high' | 'critical';
  location: {
    latitude: number;
    longitude: number;
    address: string;
  };
  description: string;
  isActive: boolean;
  reportedAt: string;
  estimatedClearTime?: string;
}

// ============================================================
// Waste Management Types
// ============================================================

export type BinStatus = 'empty' | 'filling' | 'full' | 'overflow' | 'maintenance';

export interface WasteBin {
  id: string;
  binCode: string;
  location: {
    latitude: number;
    longitude: number;
    address: string;
    ward: string;
    zone: string;
  };
  capacity: number;
  currentFill: number;
  fillPercentage: number;
  status: BinStatus;
  lastCollected: string;
  nextScheduledCollection: string;
  batteryLevel?: number;
  isOnline: boolean;
  updatedAt: string;
}

export interface WasteCollection {
  id: string;
  binId: string;
  binCode: string;
  collectedBy: string;
  vehicleId: string;
  collectedAt: string;
  fillLevelAtCollection: number;
  weight?: number;
  notes?: string;
}

// ============================================================
// Water Management Types
// ============================================================

export interface WaterReading {
  id: string;
  sensorId: string;
  location: {
    latitude: number;
    longitude: number;
    zone: string;
    pipelineId: string;
  };
  flowRate: number;
  pressure: number;
  quality: {
    ph: number;
    turbidity: number;
    chlorine: number;
    tds: number;
  };
  consumption: number;
  timestamp: string;
}

export interface WaterAlert {
  id: string;
  type: 'leak' | 'pressure_drop' | 'quality_issue' | 'overconsumption';
  severity: 'low' | 'medium' | 'high' | 'critical';
  location: {
    latitude: number;
    longitude: number;
    zone: string;
    address: string;
  };
  description: string;
  isResolved: boolean;
  detectedAt: string;
  resolvedAt?: string;
}

// ============================================================
// Energy Types
// ============================================================

export interface EnergyReading {
  id: string;
  gridSectionId: string;
  location: {
    latitude: number;
    longitude: number;
    zone: string;
    substation: string;
  };
  consumption: number;
  generation: number;
  peakDemand: number;
  powerFactor: number;
  voltage: number;
  frequency: number;
  solarGeneration?: number;
  timestamp: string;
}

export interface EnergyAlert {
  id: string;
  type: 'outage' | 'overload' | 'peak_demand' | 'voltage_fluctuation' | 'transformer_fault';
  severity: 'low' | 'medium' | 'high' | 'critical';
  location: {
    latitude: number;
    longitude: number;
    zone: string;
    address: string;
  };
  affectedConsumers?: number;
  description: string;
  isResolved: boolean;
  detectedAt: string;
  resolvedAt?: string;
}

// ============================================================
// Environment Types
// ============================================================

export type AirQualityIndex = 'good' | 'moderate' | 'sensitive' | 'unhealthy' | 'very_unhealthy' | 'hazardous';

export interface EnvironmentReading {
  id: string;
  stationId: string;
  stationName: string;
  location: {
    latitude: number;
    longitude: number;
    zone: string;
  };
  aqi: number;
  aqiCategory: AirQualityIndex;
  pollutants: {
    pm25: number;
    pm10: number;
    no2: number;
    so2: number;
    co: number;
    o3: number;
  };
  weather: {
    temperature: number;
    humidity: number;
    windSpeed: number;
    windDirection: string;
    rainfall: number;
    visibility: number;
  };
  timestamp: string;
}

// ============================================================
// Transport Types
// ============================================================

export interface TransportStop {
  id: string;
  name: string;
  code: string;
  location: {
    latitude: number;
    longitude: number;
    address: string;
  };
  routes: string[];
  amenities: string[];
  isActive: boolean;
}

export interface TransportRoute {
  id: string;
  routeNumber: string;
  name: string;
  type: 'bus' | 'metro' | 'tram' | 'ferry';
  startStop: TransportStop;
  endStop: TransportStop;
  stops: TransportStop[];
  frequency: number; // minutes
  operatingHours: { start: string; end: string };
  status: 'operational' | 'delayed' | 'suspended' | 'disrupted';
  currentDelay?: number;
  isActive: boolean;
}

// ============================================================
// Incident Types
// ============================================================

export type IncidentSeverity = 'minor' | 'moderate' | 'major' | 'critical';
export type IncidentStatus = 'reported' | 'responding' | 'contained' | 'resolved';
export type IncidentType =
  | 'fire'
  | 'flood'
  | 'accident'
  | 'medical'
  | 'crime'
  | 'infrastructure_failure'
  | 'civil_unrest'
  | 'other';

export interface Incident {
  id: string;
  incidentNumber: string;
  type: IncidentType;
  severity: IncidentSeverity;
  status: IncidentStatus;
  title: string;
  description: string;
  location: {
    latitude: number;
    longitude: number;
    address: string;
    ward?: string;
    zone?: string;
  };
  affectedPeople?: number;
  reportedBy: string;
  reportedByName: string;
  assignedTeam?: string;
  respondingUnits: string[];
  timeline: {
    id: string;
    event: string;
    timestamp: string;
    updatedBy: string;
  }[];
  resolvedAt?: string;
  createdAt: string;
  updatedAt: string;
}

// ============================================================
// Notification Types
// ============================================================

export type NotificationCategory =
  | 'complaint'
  | 'incident'
  | 'alert'
  | 'system'
  | 'report'
  | 'transport';

export interface Notification {
  id: string;
  userId: string;
  title: string;
  message: string;
  category: NotificationCategory;
  isRead: boolean;
  priority: 'low' | 'medium' | 'high' | 'urgent';
  actionUrl?: string;
  metadata?: Record<string, unknown>;
  createdAt: string;
}

// ============================================================
// Analytics & Dashboard Types
// ============================================================

export interface KPICard {
  id: string;
  title: string;
  value: number | string;
  unit?: string;
  trend?: number; // percentage change
  trendDirection?: 'up' | 'down' | 'stable';
  trendIsPositive?: boolean;
  icon?: string;
  color?: string;
  description?: string;
}

export interface DashboardStats {
  complaints: {
    total: number;
    pending: number;
    inProgress: number;
    resolved: number;
    averageResolutionTime: number;
  };
  incidents: {
    active: number;
    critical: number;
    resolvedToday: number;
  };
  traffic: {
    averageCongestion: number;
    activeAlerts: number;
    averageSpeed: number;
  };
  waste: {
    binsFullPercentage: number;
    collectionsToday: number;
    binsFull: number;
  };
  water: {
    activeLeaks: number;
    totalConsumption: number;
    qualityAlerts: number;
  };
  energy: {
    currentLoad: number;
    peakDemand: number;
    activeOutages: number;
  };
  environment: {
    averageAqi: number;
    aqiCategory: AirQualityIndex;
    stationsMonitored: number;
  };
  transport: {
    routesOperational: number;
    routesDelayed: number;
    averageDelay: number;
  };
}

// ============================================================
// Department Types
// ============================================================

export interface Department {
  id: string;
  name: string;
  code: string;
  description: string;
  headName: string;
  headEmail: string;
  contactPhone: string;
  isActive: boolean;
  createdAt: string;
}

// ============================================================
// Report Types
// ============================================================

export type ReportType =
  | 'complaints_summary'
  | 'traffic_report'
  | 'waste_collection'
  | 'water_consumption'
  | 'energy_usage'
  | 'environment_quality'
  | 'incident_report'
  | 'kpi_report';

export type ReportFormat = 'csv' | 'pdf' | 'excel';

export interface ReportRequest {
  type: ReportType;
  format: ReportFormat;
  startDate: string;
  endDate: string;
  filters?: Record<string, string | string[]>;
}

// ============================================================
// Common API Types
// ============================================================

export interface PaginatedResponse<T> {
  results: T[];
  count: number;
  next: string | null;
  previous: string | null;
  page: number;
  pageSize: number;
  totalPages: number;
}

export interface ApiError {
  message: string;
  code?: string;
  detail?: string | Record<string, string[]>;
  statusCode?: number;
}

export interface FilterParams {
  page?: number;
  pageSize?: number;
  search?: string;
  ordering?: string;
  [key: string]: string | number | boolean | undefined;
}

export interface TimeSeriesDataPoint {
  timestamp: string;
  value: number;
  label?: string;
}

export interface ChartDataPoint {
  name: string;
  value: number;
  [key: string]: string | number;
}

// ============================================================
// Audit Log Types
// ============================================================

export interface AuditLog {
  id: string;
  userId: string;
  userName: string;
  action: string;
  resourceType: string;
  resourceId: string;
  details: Record<string, unknown>;
  ipAddress: string;
  userAgent: string;
  timestamp: string;
}

// ============================================================
// System Settings Types
// ============================================================

export interface SystemSetting {
  key: string;
  value: string | number | boolean;
  category: string;
  description: string;
  isPublic: boolean;
  updatedAt: string;
}
