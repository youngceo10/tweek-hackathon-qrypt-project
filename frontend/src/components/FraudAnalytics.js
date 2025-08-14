import React, { useState, useEffect } from 'react';
import {
  Container, Grid, Card, CardContent, Typography, Box, Chip, Avatar, List, ListItem, ListItemText, ListItemIcon, Button, Tooltip, Divider
} from '@mui/material';
import { Shield, Warning, TrendingDown, TrendingUp, Bolt, CheckCircle } from '@mui/icons-material';
import { LineChart, lineElementClasses } from '@mui/x-charts/LineChart';
import { BarChart } from '@mui/x-charts/BarChart';
import { motion } from 'framer-motion';
import QLoader from './QLoader';

const rand = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
const ghc = (n) => new Intl.NumberFormat('en-GH', { style: 'currency', currency: 'GHS' }).format(n);

const FraudAnalytics = () => {
  const [loading, setLoading] = useState(false);
  const [stats, setStats] = useState({
    checks: 15234,
    blocked: 128,
    falsePositives: 9,
    detection: 99.94,
    avgScore: 0.18,
  });

  const [alerts, setAlerts] = useState([]);

  const refresh = () => {
    setLoading(true);
    setTimeout(() => {
      setStats((s) => ({
        ...s,
        checks: s.checks + rand(120, 420),
        blocked: s.blocked + rand(1, 4),
        falsePositives: Math.max(0, s.falsePositives + rand(-1, 1)),
        avgScore: Math.max(0.1, Math.min(0.35, (s.avgScore + (Math.random() - 0.5) * 0.02)))
      }));
      setAlerts((a) => [
        {
          id: Date.now(),
          severity: Math.random() > 0.6 ? 'HIGH' : Math.random() > 0.3 ? 'MEDIUM' : 'LOW',
          message: ['Velocity spike', 'Geo anomaly', 'Device mismatch', 'Large GHS transfer'][rand(0,3)],
          amount: ghc(rand(120, 12000)),
          time: new Date().toLocaleTimeString()
        },
        ...a.slice(0, 6)
      ]);
      setLoading(false);
    }, 700);
  };

  useEffect(() => {
    refresh();
    const t = setInterval(refresh, 15000);
    return () => clearInterval(t);
  }, []);

  const sevColor = (s) => s === 'HIGH' ? '#ef4444' : s === 'MEDIUM' ? '#f59e0b' : '#10b981';

  const lineData = Array.from({ length: 12 }, (_, i) => ({ x: i, y: rand(40, 95) }));
  const barData = [rand(20,50), rand(10,30), rand(5,20), rand(2,10)];

  return (
    <Container maxWidth="xl" sx={{ py: 3 }}>
      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }}>
        <Box display="flex" alignItems="center" justifyContent="space-between" mb={3}>
          <Box>
            <Typography variant="h4" fontWeight={700}>Fraud Analytics</Typography>
            <Typography variant="subtitle2" color="text.secondary">Real-time protection powered by QRYPT</Typography>
          </Box>
          <Box display="flex" alignItems="center" gap={2}>
            <Chip icon={<Shield />} label="Quantum-grade" color="success" variant="outlined" />
            <Button variant="contained" onClick={refresh} disabled={loading} startIcon={loading ? <QLoader size={16} color="#fff" duration={1.1} text="" /> : <Bolt />}>
              Refresh
            </Button>
          </Box>
        </Box>

        <Grid container spacing={3}>
          <Grid item xs={12} sm={6} md={3}>
            <Card><CardContent>
              <Typography variant="overline" color="text.secondary">Total Checks</Typography>
              <Typography variant="h5" fontWeight={700}>{stats.checks.toLocaleString()}</Typography>
              <Box mt={1} display="flex" alignItems="center" gap={1}>
                <TrendingUp color="success" fontSize="small" />
                <Typography variant="caption" color="success.main">+2.1% today</Typography>
              </Box>
            </CardContent></Card>
          </Grid>
          <Grid item xs={12} sm={6} md={3}>
            <Card><CardContent>
              <Typography variant="overline" color="text.secondary">Blocked</Typography>
              <Typography variant="h5" fontWeight={700}>{stats.blocked}</Typography>
              <Box mt={1} display="flex" alignItems="center" gap={1}>
                <Shield color="success" fontSize="small" />
                <Typography variant="caption" color="text.secondary">Auto + human review</Typography>
              </Box>
            </CardContent></Card>
          </Grid>
          <Grid item xs={12} sm={6} md={3}>
            <Card><CardContent>
              <Typography variant="overline" color="text.secondary">False Positives</Typography>
              <Typography variant="h5" fontWeight={700}>{stats.falsePositives}</Typography>
              <Box mt={1} display="flex" alignItems="center" gap={1}>
                <TrendingDown color="warning" fontSize="small" />
                <Typography variant="caption" color="warning.main">-0.3% this week</Typography>
              </Box>
            </CardContent></Card>
          </Grid>
          <Grid item xs={12} sm={6} md={3}>
            <Card><CardContent>
              <Typography variant="overline" color="text.secondary">Detection Rate</Typography>
              <Typography variant="h5" fontWeight={700}>{stats.detection}%</Typography>
              <Box mt={1} display="flex" alignItems="center" gap={1}>
                <CheckCircle color="success" fontSize="small" />
                <Typography variant="caption" color="text.secondary">QRYPT ML Ensemble</Typography>
              </Box>
            </CardContent></Card>
          </Grid>

          {/* Desktop Layout */}
          <Grid item xs={12} md={8} sx={{ display: { xs: 'none', md: 'block' } }}>
            <Card sx={{ minHeight: '500px' }}>
              <CardContent>
                <Box display="flex" alignItems="center" justifyContent="space-between" mb={1}>
                  <Typography variant="subtitle1" fontWeight={700}>Recent Alerts</Typography>
                  <Typography variant="caption" color="text.secondary">Newest first</Typography>
                </Box>
                <Divider sx={{ mb: 1 }} />
                <Box sx={{ maxHeight: '420px', overflow: 'auto' }}>
                  <List>
                    {alerts.map((a) => (
                      <ListItem key={a.id} sx={{ px: 0 }}>
                        <ListItemIcon>
                          <Avatar sx={{ bgcolor: sevColor(a.severity) }}>
                            <Warning />
                          </Avatar>
                        </ListItemIcon>
                        <ListItemText
                          primary={<Box display="flex" justifyContent="space-between" alignItems="center">
                            <Typography variant="subtitle2">{a.message}</Typography>
                            <Chip size="small" label={a.severity} sx={{ bgcolor: `${sevColor(a.severity)}22`, color: sevColor(a.severity) }} />
                          </Box>}
                          secondary={<Typography variant="caption" color="text.secondary">{a.time} • {a.amount}</Typography>}
                        />
                      </ListItem>
                    ))}
                    {alerts.length === 0 && (
                      <Box py={3} display="flex" alignItems="center" justifyContent="center">
                        <QLoader text="Listening for alerts" />
                      </Box>
                    )}
                  </List>
                </Box>
              </CardContent>
            </Card>
          </Grid>

          <Grid item xs={12} md={4} sx={{ display: { xs: 'none', md: 'block' } }}>
            <Grid container spacing={0.5} sx={{ height: '500px', mt: -28 }}>
              <Grid item xs={12}>
                <Card sx={{ height: '240px' }}>
                  <CardContent sx={{ height: '100%', display: 'flex', flexDirection: 'column', py: 0.5 }}>
                    <Box display="flex" justifyContent="space-between" alignItems="center" mb={0.25}>
                      <Typography variant="subtitle1" fontWeight={700} fontSize="0.85rem">Fraud Risk Index</Typography>
                      <Tooltip title="Lower is better">
                        <Chip size="small" label={`${stats.avgScore.toFixed(2)}`} />
                      </Tooltip>
                    </Box>
                    <Box sx={{ flex: 1, minHeight: 0 }}>
                      <LineChart
                        height={180}
                        series={[{ data: lineData.map(p => p.y), showMark: false, area: true, label: 'Risk' }]}
                        xAxis={[{ scaleType: 'point', data: lineData.map(p => `${p.x}h`) }]}
                        sx={{ [`& .${lineElementClasses.root}`]: { strokeWidth: 2 } }}
                      />
                    </Box>
                  </CardContent>
                </Card>
              </Grid>
              
              <Grid item xs={12}>
                <Card sx={{ height: '240px' }}>
                  <CardContent sx={{ height: '100%', display: 'flex', flexDirection: 'column', py: 0.5 }}>
                    <Typography variant="subtitle1" fontWeight={700} mb={0.25} fontSize="0.85rem">Top Triggers</Typography>
                    <Box sx={{ flex: 1, minHeight: 0 }}>
                      <BarChart
                        height={180}
                        xAxis={[{ scaleType: 'band', data: ['Velocity', 'Geo', 'Device', 'Amount'] }]}
                        series={[{ data: barData, label: 'Alerts' }]}
                      />
                    </Box>
                  </CardContent>
                </Card>
              </Grid>
            </Grid>
          </Grid>

          {/* Mobile Layout - All cards stacked */}
          <Grid item xs={12} sx={{ display: { xs: 'block', md: 'none' } }}>
            <Card sx={{ mb: 3 }}>
              <CardContent>
                <Box display="flex" alignItems="center" justifyContent="space-between" mb={2}>
                  <Typography variant="subtitle1" fontWeight={700}>Recent Alerts</Typography>
                  <Typography variant="caption" color="text.secondary">Newest first</Typography>
                </Box>
                <Divider sx={{ mb: 2 }} />
                <Box sx={{ maxHeight: '400px', overflow: 'auto' }}>
                  <List>
                    {alerts.map((a) => (
                      <ListItem key={a.id} sx={{ px: 0 }}>
                        <ListItemIcon>
                          <Avatar sx={{ bgcolor: sevColor(a.severity), width: 32, height: 32 }}>
                            <Warning fontSize="small" />
                          </Avatar>
                        </ListItemIcon>
                        <ListItemText
                          primary={<Box display="flex" justifyContent="space-between" alignItems="center" flexWrap="wrap" gap={1}>
                            <Typography variant="body2" fontWeight={600}>{a.message}</Typography>
                            <Chip size="small" label={a.severity} sx={{ bgcolor: `${sevColor(a.severity)}22`, color: sevColor(a.severity) }} />
                          </Box>}
                          secondary={<Typography variant="caption" color="text.secondary">{a.time} • {a.amount}</Typography>}
                        />
                      </ListItem>
                    ))}
                    {alerts.length === 0 && (
                      <Box py={3} display="flex" alignItems="center" justifyContent="center">
                        <QLoader text="Listening for alerts" />
                      </Box>
                    )}
                  </List>
                </Box>
              </CardContent>
            </Card>
          </Grid>

          <Grid item xs={12} sx={{ display: { xs: 'block', md: 'none' } }}>
            <Card sx={{ mb: 3 }}>
              <CardContent>
                <Box display="flex" justifyContent="space-between" alignItems="center" mb={2}>
                  <Typography variant="subtitle1" fontWeight={700}>Fraud Risk Index</Typography>
                  <Tooltip title="Lower is better">
                    <Chip size="small" label={`Avg: ${stats.avgScore.toFixed(2)}`} />
                  </Tooltip>
                </Box>
                <Box sx={{ height: '250px' }}>
                  <LineChart
                    height={250}
                    series={[{ data: lineData.map(p => p.y), showMark: false, area: true, label: 'Risk' }]}
                    xAxis={[{ scaleType: 'point', data: lineData.map(p => `${p.x}h`) }]}
                    sx={{ [`& .${lineElementClasses.root}`]: { strokeWidth: 2 } }}
                  />
                </Box>
              </CardContent>
            </Card>
          </Grid>

          <Grid item xs={12} sx={{ display: { xs: 'block', md: 'none' } }}>
            <Card>
              <CardContent>
                <Typography variant="subtitle1" fontWeight={700} mb={2}>Top Triggers</Typography>
                <Box sx={{ height: '250px' }}>
                  <BarChart
                    height={250}
                    xAxis={[{ scaleType: 'band', data: ['Velocity', 'Geo', 'Device', 'Amount'] }]}
                    series={[{ data: barData, label: 'Alerts' }]}
                  />
                </Box>
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      </motion.div>
    </Container>
  );
};

export default FraudAnalytics;
