import React, { useState, useEffect } from 'react';
import {
  ThemeProvider,
  createTheme,
  CssBaseline,
  AppBar,
  Toolbar,
  Typography,
  Container,
  Grid,
  Card,
  CardContent,
  Box,
  Tabs,
  Tab,
  Paper,
  Chip,
  Alert,
  TextField,
  Button,
  IconButton,
  Badge,
  List,
  ListItem,
  ListItemText,
  ListItemIcon,
  CircularProgress,
  Fab,
} from '@mui/material';
import {
  School,
  SmartToy,
  Warning,
  CheckCircle,
  WaterDrop,
  ElectricBolt,
  AirlineSeatReclineNormal,
  Send,
  Refresh,
  Analytics,
  Nature,
} from '@mui/icons-material';
import Plot from 'react-plotly.js';
import axios from 'axios';
import './App.css';

// Ultra-modern color theme
const modernTheme = createTheme({
  palette: {
    mode: 'dark',
    primary: {
      main: '#7877c6',
      light: '#a5a4d4',
      dark: '#5a5999',
    },
    secondary: {
      main: '#ff77c6',
      light: '#ffa8d4',
      dark: '#cc5a99',
    },
    background: {
      default: '#0f0f23',
      paper: 'rgba(255, 255, 255, 0.05)',
    },
    text: {
      primary: '#ffffff',
      secondary: 'rgba(255, 255, 255, 0.7)',
    },
    success: {
      main: '#00d4aa',
      light: '#4dffc7',
      dark: '#00a085',
    },
    error: {
      main: '#ff6b6b',
      light: '#ff9f9f',
      dark: '#cc5555',
    },
    warning: {
      main: '#ffd93d',
      light: '#ffe066',
      dark: '#ccad31',
    },
    info: {
      main: '#78dbff',
      light: '#a8e6ff',
      dark: '#5bb0cc',
    },
  },
  typography: {
    fontFamily: '"Inter", "Segoe UI", "Roboto", "Helvetica Neue", sans-serif',
    h4: {
      fontWeight: 800,
      background: 'linear-gradient(135deg, #7877c6 0%, #ff77c6 50%, #78dbff 100%)',
      WebkitBackgroundClip: 'text',
      WebkitTextFillColor: 'transparent',
      letterSpacing: '-0.02em',
    },
    h5: {
      fontWeight: 700,
      letterSpacing: '-0.01em',
    },
    h6: {
      fontWeight: 600,
      letterSpacing: '-0.005em',
    },
    body1: {
      lineHeight: 1.6,
    },
    body2: {
      lineHeight: 1.5,
    },
  },
  components: {
    MuiCard: {
      styleOverrides: {
        root: {
          background: 'rgba(255, 255, 255, 0.05)',
          backdropFilter: 'blur(20px) saturate(120%)',
          WebkitBackdropFilter: 'blur(20px) saturate(120%)',
          border: '1px solid rgba(255, 255, 255, 0.1)',
          borderRadius: '20px',
          boxShadow: '0 8px 32px rgba(0, 0, 0, 0.3), 0 2px 16px rgba(120, 119, 198, 0.1), inset 0 1px 0 rgba(255, 255, 255, 0.1)',
          transition: 'all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94)',
          position: 'relative',
          overflow: 'hidden',
          '&:hover': {
            transform: 'translateY(-5px) scale(1.02)',
            boxShadow: '0 20px 60px rgba(0, 0, 0, 0.4), 0 8px 32px rgba(120, 119, 198, 0.2), inset 0 1px 0 rgba(255, 255, 255, 0.2)',
            borderColor: 'rgba(120, 119, 198, 0.3)',
          },
        },
      },
    },
    MuiAppBar: {
      styleOverrides: {
        root: {
          background: 'rgba(15, 15, 35, 0.9)',
          backdropFilter: 'blur(20px) saturate(120%)',
          WebkitBackdropFilter: 'blur(20px) saturate(120%)',
          borderBottom: '1px solid rgba(120, 119, 198, 0.1)',
          boxShadow: '0 4px 20px rgba(0, 0, 0, 0.3)',
        },
      },
    },
    MuiTab: {
      styleOverrides: {
        root: {
          textTransform: 'none',
          fontWeight: 600,
          fontSize: '16px',
          letterSpacing: '-0.01em',
          transition: 'all 0.3s ease',
          '&:hover': {
            color: '#7877c6',
            textShadow: '0 0 8px rgba(120, 119, 198, 0.4)',
          },
        },
      },
    },
    MuiPaper: {
      styleOverrides: {
        root: {
          backgroundImage: 'none',
        },
      },
    },
    MuiFab: {
      styleOverrides: {
        root: {
          background: 'linear-gradient(135deg, #7877c6 0%, #ff77c6 100%)',
          boxShadow: '0 8px 20px rgba(120, 119, 198, 0.3)',
          '&:hover': {
            background: 'linear-gradient(135deg, #8a89d1 0%, #ff8dd1 100%)',
            boxShadow: '0 12px 30px rgba(120, 119, 198, 0.4)',
            transform: 'scale(1.1)',
          },
        },
      },
    },
  },
});

interface TabPanelProps {
  children?: React.ReactNode;
  index: number;
  value: number;
}

function TabPanel({ children, value, index }: TabPanelProps) {
  return (
    <div role="tabpanel" hidden={value !== index}>
      {value === index && <Box sx={{ p: 3 }}>{children}</Box>}
    </div>
  );
}

function App() {
  const [tabValue, setTabValue] = useState(0);
  const [loading, setLoading] = useState(true);
  const [stats, setStats] = useState<any>(null);
  const [conflicts, setConflicts] = useState<any[]>([]);
  const [attendance, setAttendance] = useState<any[]>([]);
  const [ecoAlerts, setEcoAlerts] = useState<any[]>([]);
  const [sensors, setSensors] = useState<any[]>([]);
  const [chatQuery, setChatQuery] = useState('');
  const [chatResponse, setChatResponse] = useState<any>(null);
  const [chatLoading, setChatLoading] = useState(false);

  const API_BASE = 'http://localhost:8000';

  useEffect(() => {
    fetchAllData();
    const interval = setInterval(fetchAllData, 30000); // Refresh every 30 seconds
    return () => clearInterval(interval);
  }, []);

  const fetchAllData = async () => {
    try {
      setLoading(true);
      const [statsRes, conflictsRes, attendanceRes, ecoRes, sensorsRes] = await Promise.all([
        axios.get(`${API_BASE}/dashboard/stats`).catch(() => ({ data: {} })),
        axios.get(`${API_BASE}/conflicts`).catch(() => ({ data: [] })),
        axios.get(`${API_BASE}/attendance/anomalies`).catch(() => ({ data: [] })),
        axios.get(`${API_BASE}/eco/alerts`).catch(() => ({ data: [] })),
        axios.get(`${API_BASE}/sensors/latest`).catch(() => ({ data: [] })),
      ]);

      setStats(statsRes.data);
      setConflicts(conflictsRes.data);
      setAttendance(attendanceRes.data);
      setEcoAlerts(ecoRes.data);
      setSensors(sensorsRes.data);
    } catch (error) {
      console.error('Failed to fetch data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleChatSubmit = async () => {
    if (!chatQuery.trim()) return;
    
    setChatLoading(true);
    try {
      const response = await axios.get(`${API_BASE}/chat?query=${encodeURIComponent(chatQuery)}`);
      setChatResponse(response.data);
    } catch (error) {
      console.error('Chat failed:', error);
    } finally {
      setChatLoading(false);
    }
  };

  const renderOverviewCards = () => (
    <Grid container spacing={3}>
      <Grid item xs={12} md={3}>
        <Card>
          <CardContent>
            <Box display="flex" alignItems="center" justifyContent="space-between">
              <Box>
                <Typography color="textSecondary" gutterBottom>
                  Students
                </Typography>
                <Typography variant="h4">
                  {stats?.total_students || 0}
                </Typography>
              </Box>
              <School color="primary" sx={{ fontSize: 40 }} />
            </Box>
          </CardContent>
        </Card>
      </Grid>
      
      <Grid item xs={12} md={3}>
        <Card>
          <CardContent>
            <Box display="flex" alignItems="center" justifyContent="space-between">
              <Box>
                <Typography color="textSecondary" gutterBottom>
                  Conflicts
                </Typography>
                <Typography variant="h4" color={conflicts.length > 0 ? 'error' : 'success'}>
                  {conflicts.length}
                </Typography>
              </Box>
              <Badge badgeContent={conflicts.length} color="error">
                <Warning color={conflicts.length > 0 ? 'error' : 'disabled'} sx={{ fontSize: 40 }} />
              </Badge>
            </Box>
          </CardContent>
        </Card>
      </Grid>
      
      <Grid item xs={12} md={3}>
        <Card>
          <CardContent>
            <Box display="flex" alignItems="center" justifyContent="space-between">
              <Box>
                <Typography color="textSecondary" gutterBottom>
                  Eco Alerts
                </Typography>
                <Typography variant="h4" color={ecoAlerts.length > 0 ? 'warning' : 'success'}>
                  {ecoAlerts.length}
                </Typography>
              </Box>
              <Badge badgeContent={ecoAlerts.length} color="warning">
                <Nature color={ecoAlerts.length > 0 ? 'warning' : 'success'} sx={{ fontSize: 40 }} />
              </Badge>
            </Box>
          </CardContent>
        </Card>
      </Grid>
      
      <Grid item xs={12} md={3}>
        <Card>
          <CardContent>
            <Box display="flex" alignItems="center" justifyContent="space-between">
              <Box>
                <Typography color="textSecondary" gutterBottom>
                  Active Sensors
                </Typography>
                <Typography variant="h4" color="info">
                  {stats?.active_sensors || 0}
                </Typography>
              </Box>
              <Analytics color="info" sx={{ fontSize: 40 }} />
            </Box>
          </CardContent>
        </Card>
      </Grid>
    </Grid>
  );

  const renderAcademicTab = () => (
    <Grid container spacing={3}>
      <Grid item xs={12} lg={6}>
        <Card>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              🚨 Timetable Conflicts
            </Typography>
            {conflicts.length === 0 ? (
              <Alert severity="success" icon={<CheckCircle />}>
                No conflicts detected! Campus scheduling is optimal.
              </Alert>
            ) : (
              <List>
                {conflicts.map((conflict: any, index: number) => (
                  <ListItem key={index}>
                    <ListItemIcon>
                      <Warning color="error" />
                    </ListItemIcon>
                    <ListItemText
                      primary={`${conflict.room} - ${conflict.time}`}
                      secondary={
                        <Box>
                          <Typography variant="body2" color="textSecondary">
                            {conflict.message}
                          </Typography>
                          <Box mt={1}>
                            {conflict.affected_courses?.map((course: string, i: number) => (
                              <Chip
                                key={i}
                                label={course}
                                size="small"
                                color="error"
                                variant="outlined"
                                sx={{ mr: 1, mb: 1 }}
                              />
                            ))}
                          </Box>
                          <Typography variant="caption" color="primary">
                            💡 {conflict.recommendation}
                          </Typography>
                        </Box>
                      }
                    />
                  </ListItem>
                ))}
              </List>
            )}
          </CardContent>
        </Card>
      </Grid>
      
      <Grid item xs={12} lg={6}>
        <Card>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              📊 Attendance Anomalies
            </Typography>
            {attendance.length === 0 ? (
              <Alert severity="success">
                All students showing healthy attendance patterns!
              </Alert>
            ) : (
              <List>
                {attendance.map((anomaly: any, index: number) => (
                  <ListItem key={index}>
                    <ListItemIcon>
                      <AirlineSeatReclineNormal color="warning" />
                    </ListItemIcon>
                    <ListItemText
                      primary={`Student ${anomaly.student_id}`}
                      secondary={
                        <Box>
                          <Typography variant="body2">
                            Pattern: {anomaly.pattern}
                          </Typography>
                          <Typography variant="body2" color="textSecondary">
                            Attendance Rate: {(anomaly.attendance_rate * 100).toFixed(1)}%
                          </Typography>
                          <Typography variant="caption" color="primary">
                            💡 {anomaly.recommendation}
                          </Typography>
                        </Box>
                      }
                    />
                  </ListItem>
                ))}
              </List>
            )}
          </CardContent>
        </Card>
      </Grid>
    </Grid>
  );

  const renderEcoTab = () => (
    <Grid container spacing={3}>
      <Grid item xs={12}>
        <Card>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              🌱 Environmental Monitoring
            </Typography>
            {sensors.length > 0 && (
              <Plot
                data={[
                  {
                    x: sensors.map((s: any) => s.location),
                    y: sensors.map((s: any) => s.temperature),
                    type: 'bar',
                    name: 'Temperature (°C)',
                    marker: { color: '#ff77c6' },
                  },
                  {
                    x: sensors.map((s: any) => s.location),
                    y: sensors.map((s: any) => s.humidity),
                    type: 'bar',
                    name: 'Humidity (%)',
                    marker: { color: '#78dbff' },
                    yaxis: 'y2',
                  },
                ]}
                layout={{
                  title: 'Real-time Environmental Data',
                  paper_bgcolor: 'rgba(0,0,0,0)',
                  plot_bgcolor: 'rgba(0,0,0,0)',
                  font: { color: 'white' },
                  xaxis: { title: 'Location', color: 'white' },
                  yaxis: { title: 'Temperature (°C)', color: 'white' },
                  yaxis2: {
                    title: 'Humidity (%)',
                    overlaying: 'y',
                    side: 'right',
                    color: 'white',
                  },
                  legend: { font: { color: 'white' } },
                }}
                style={{ width: '100%', height: '400px' }}
                config={{ displayModeBar: false }}
              />
            )}
          </CardContent>
        </Card>
      </Grid>
      
      <Grid item xs={12}>
        <Card>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              🚨 Environmental Alerts
            </Typography>
            {ecoAlerts.length === 0 ? (
              <Alert severity="success">
                All environmental parameters are within optimal ranges!
              </Alert>
            ) : (
              <List>
                {ecoAlerts.map((alert: any, index: number) => (
                  <ListItem key={index}>
                    <ListItemIcon>
                      {alert.parameter === 'soil_moisture' ? (
                        <WaterDrop color="primary" />
                      ) : alert.parameter === 'energy_usage' ? (
                        <ElectricBolt color="warning" />
                      ) : (
                        <Warning color="error" />
                      )}
                    </ListItemIcon>
                    <ListItemText
                      primary={`${alert.location} - ${alert.parameter}`}
                      secondary={
                        <Box>
                          <Typography variant="body2">
                            Current: {alert.current_value}
                            {alert.parameter === 'soil_moisture' ? '%' : 
                             alert.parameter === 'energy_usage' ? ' kWh' : ''}
                          </Typography>
                          <Chip
                            label={alert.severity}
                            size="small"
                            color={alert.severity === 'High' ? 'error' : 'warning'}
                            sx={{ mt: 1, mr: 1 }}
                          />
                          <Typography variant="caption" color="primary" display="block" mt={1}>
                            💡 {alert.action_required}
                          </Typography>
                        </Box>
                      }
                    />
                  </ListItem>
                ))}
              </List>
            )}
          </CardContent>
        </Card>
      </Grid>
    </Grid>
  );

  const renderChatTab = () => (
    <Grid container spacing={3}>
      <Grid item xs={12}>
        <Card>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              🤖 Campus AI Brain
            </Typography>
            <Typography variant="body2" color="textSecondary" gutterBottom>
              Ask me anything about the campus! I can help with conflicts, attendance, eco-monitoring, and more.
            </Typography>
            
            <Box display="flex" gap={2} mt={3}>
              <TextField
                fullWidth
                placeholder="Ask the Campus Brain... (e.g., 'Any conflicts today?', 'Do we need to water the gardens?')"
                value={chatQuery}
                onChange={(e) => setChatQuery(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && handleChatSubmit()}
                disabled={chatLoading}
              />
              <Button
                variant="contained"
                onClick={handleChatSubmit}
                disabled={chatLoading || !chatQuery.trim()}
                startIcon={chatLoading ? <CircularProgress size={20} /> : <Send />}
              >
                {chatLoading ? 'Thinking...' : 'Ask'}
              </Button>
            </Box>
            
            {chatResponse && (
              <Paper
                sx={{
                  mt: 3,
                  p: 3,
                  background: 'linear-gradient(135deg, rgba(120, 119, 198, 0.2) 0%, rgba(255, 119, 198, 0.1) 100%)',
                  borderRadius: 3,
                  border: '1px solid rgba(120, 119, 198, 0.2)',
                  backdropFilter: 'blur(10px)',
                }}
              >
                <Box display="flex" alignItems="flex-start" gap={2}>
                  <SmartToy color="primary" />
                  <Box flex={1}>
                    <Typography variant="body1" sx={{ whiteSpace: 'pre-line' }}>
                      {chatResponse.answer}
                    </Typography>
                    <Box mt={2} display="flex" alignItems="center" gap={2}>
                      <Chip
                        label={`Confidence: ${(chatResponse.confidence * 100).toFixed(0)}%`}
                        size="small"
                        color="primary"
                      />
                      <Typography variant="caption" color="textSecondary">
                        Sources: {chatResponse.sources.join(', ')}
                      </Typography>
                    </Box>
                  </Box>
                </Box>
              </Paper>
            )}
            
            <Box mt={3}>
              <Typography variant="subtitle2" gutterBottom>
                💡 Try these questions:
              </Typography>
              <Box display="flex" flexWrap="wrap" gap={1}>
                {[
                  'Any conflicts today?',
                  'Do we need to water the gardens?',
                  'How is energy usage?',
                  'Any attendance problems?',
                  "What's the campus status?"
                ].map((question, index) => (
                  <Chip
                    key={index}
                    label={question}
                    variant="outlined"
                    clickable
                    onClick={() => setChatQuery(question)}
                    size="small"
                  />
                ))}
              </Box>
            </Box>
          </CardContent>
        </Card>
      </Grid>
    </Grid>
  );

  if (loading && !stats) {
    return (
      <ThemeProvider theme={modernTheme}>
        <CssBaseline />
        <Box
          display="flex"
          justifyContent="center"
          alignItems="center"
          minHeight="100vh"
          flexDirection="column"
          sx={{
            background: 'linear-gradient(135deg, #0f0f23 0%, #1a1a2e 25%, #16213e 50%, #0f3460 100%)',
          }}
        >
          <CircularProgress size={60} />
          <Typography variant="h6" mt={2}>
            🧠 Initializing Campus NeuroTwin...
          </Typography>
        </Box>
      </ThemeProvider>
    );
  }

  return (
    <ThemeProvider theme={modernTheme}>
      <CssBaseline />
      <AppBar position="fixed" elevation={0}>
        <Toolbar>
          <Box display="flex" alignItems="center" flexGrow={1}>
            <SmartToy sx={{ mr: 2, fontSize: 32 }} />
            <Box>
              <Typography 
                variant="h5" 
                component="div" 
                fontWeight="bold"
                className="gradient-text"
                sx={{ 
                  background: 'linear-gradient(135deg, #7877c6 0%, #ff77c6 50%, #78dbff 100%)',
                  WebkitBackgroundClip: 'text',
                  WebkitTextFillColor: 'transparent',
                  textShadow: 'none'
                }}
              >
                Campus NeuroTwin
              </Typography>
              <Typography variant="caption" color="textSecondary" sx={{ opacity: 0.8 }}>
                AI-First Campus Digitization | The Digital Brain
              </Typography>
            </Box>
          </Box>
          <IconButton color="inherit" onClick={fetchAllData} disabled={loading}>
            <Refresh />
          </IconButton>
        </Toolbar>
      </AppBar>
      
      <Container maxWidth="xl" sx={{ mt: 10, mb: 4 }}>
        <Box mb={4}>
          {renderOverviewCards()}
        </Box>
        
        <Paper sx={{ width: '100%' }}>
          <Tabs
            value={tabValue}
            onChange={(_, newValue) => setTabValue(newValue)}
            variant="fullWidth"
            textColor="primary"
            indicatorColor="primary"
          >
            <Tab icon={<School />} label="Academic Intelligence" />
            <Tab icon={<Nature />} label="Eco Monitoring" />
            <Tab icon={<SmartToy />} label="AI Assistant" />
          </Tabs>
          
          <TabPanel value={tabValue} index={0}>
            {renderAcademicTab()}
          </TabPanel>
          
          <TabPanel value={tabValue} index={1}>
            {renderEcoTab()}
          </TabPanel>
          
          <TabPanel value={tabValue} index={2}>
            {renderChatTab()}
          </TabPanel>
        </Paper>
        
        {stats && (
          <Box mt={3} textAlign="center">
            <Typography variant="caption" color="textSecondary">
              Last updated: {new Date(stats.last_updated).toLocaleString()}
            </Typography>
          </Box>
        )}
      </Container>
      
      <Fab
        color="primary"
        sx={{ position: 'fixed', bottom: 16, right: 16 }}
        onClick={() => setTabValue(2)}
      >
        <SmartToy />
      </Fab>
    </ThemeProvider>
  );
}

export default App;
