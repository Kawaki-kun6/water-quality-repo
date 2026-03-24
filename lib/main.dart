import 'dart:async';

import 'package:connectivity_plus/connectivity_plus.dart';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:supabase_flutter/supabase_flutter.dart';
import 'package:flutter/services.dart';
import 'package:fl_chart/fl_chart.dart';

const supabaseUrl = 'https://wgpkladxowmirmubsrkv.supabase.co';
const supabaseAnonKey =
    'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6IndncGtsYWR4b3dtaXJtdWJzcmt2Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjcyNjM4NTMsImV4cCI6MjA4MjgzOTg1M30.ETowKepKn5IjLC8yvNwkVWvIMrBxuZVlBrEsoNfs0yE';

// ───────────── MAIN ─────────────
void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Supabase.initialize(url: supabaseUrl, anonKey: supabaseAnonKey);

  await SystemChrome.setPreferredOrientations([
    DeviceOrientation.portraitUp,
    DeviceOrientation.portraitDown,
  ]);

  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: SplashScreen(),
    );
  }
}

// ───────────── SPLASH SCREEN ─────────────
class SplashScreen extends StatefulWidget {
  const SplashScreen({super.key});

  @override
  State<SplashScreen> createState() => _SplashScreenState();
}

class _SplashScreenState extends State<SplashScreen> {
  @override
  void initState() {
    super.initState();
    _checkConnection();
  }

  Future<bool> _hasInternet() async {
    try {
      final response = await http
          .get(Uri.parse('https://clients3.google.com/generate_204'))
          .timeout(const Duration(seconds: 5));
      return response.statusCode == 204;
    } catch (_) {
      return false;
    }
  }

  Future<void> _checkConnection() async {
    var connectivity = await Connectivity().checkConnectivity();
    if (connectivity == ConnectivityResult.none) {
      _goNoInternet();
      return;
    }

    bool real = await _hasInternet();
    if (!mounted) return;

    if (real) {
      Navigator.pushReplacement(
        context,
        MaterialPageRoute(
          builder: (_) => const MyHomePage(title: 'Water Quality Tester'),
        ),
      );
    } else {
      _goNoInternet();
    }
  }

  void _goNoInternet() {
    Navigator.pushReplacement(
      context,
      MaterialPageRoute(builder: (_) => const NoInternetScreen()),
    );
  }

  @override
  Widget build(BuildContext context) {
    return const Scaffold(
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(Icons.water_drop, size: 120, color: Colors.blue),
            SizedBox(height: 30),
            CircularProgressIndicator(),
            SizedBox(height: 20),
            Text("Checking connection..."),
          ],
        ),
      ),
    );
  }
}

// ───────────── NO INTERNET ─────────────
class NoInternetScreen extends StatelessWidget {
  const NoInternetScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Center(
        child: ElevatedButton(
          child: const Text("Retry"),
          onPressed: () {
            Navigator.pushReplacement(
              context,
              MaterialPageRoute(builder: (_) => const SplashScreen()),
            );
          },
        ),
      ),
    );
  }
}

// ───────────── HALF CIRCLE ─────────────
class HalfCirclePainter extends CustomPainter {
  final double progress;
  final Color color;

  HalfCirclePainter(this.progress, this.color);

  @override
  void paint(Canvas canvas, Size size) {
    final background = Paint()
      ..color = Colors.grey.shade300
      ..strokeWidth = 12
      ..style = PaintingStyle.stroke
      ..strokeCap = StrokeCap.round;

    final foreground = Paint()
      ..color = color
      ..strokeWidth = 12
      ..style = PaintingStyle.stroke
      ..strokeCap = StrokeCap.round;

    final rect = Rect.fromLTWH(0, 0, size.width, size.width);

    canvas.drawArc(rect, 3.14, 3.14, false, background);
    canvas.drawArc(rect, 3.14, 3.14 * progress, false, foreground);
  }

  @override
  bool shouldRepaint(covariant CustomPainter oldDelegate) => true;
}

// ───────────── GRAPH ─────────────
class MultiSensorGraph extends StatelessWidget {
  final List<Map<String, dynamic>> readings;

  const MultiSensorGraph({super.key, required this.readings});

  double _parse(dynamic v) => double.tryParse(v.toString()) ?? 0;

  List<FlSpot> _spots(String field) {
    List<FlSpot> list = [];
    for (int i = 0; i < readings.length; i++) {
      list.add(FlSpot(i.toDouble(), _parse(readings[i][field])));
    }
    return list;
  }

  @override
  Widget build(BuildContext context) {
    return Container(
      height: 260,
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(20),
      ),
      child: LineChart(
        LineChartData(
          gridData: FlGridData(show: true),
          borderData: FlBorderData(show: false),
          titlesData: FlTitlesData(show: false),
          lineBarsData: [
            LineChartBarData(
              spots: _spots('phSensor'),
              isCurved: true,
              color: Colors.green,
              barWidth: 3,
              dotData: FlDotData(
                show: true,
                checkToShowDot: (spot, barData) {
                  return spot.x == 0; // ONLY first point
                },
                getDotPainter: (spot, percent, bar, index) {
                  return FlDotCirclePainter(
                    radius: 5,
                    color: Colors.green,
                    strokeWidth: 2,
                    strokeColor: Colors.white,
                  );
                },
              ),
            ),
            LineChartBarData(
              spots: _spots('salinity'),
              isCurved: true,
              color: Colors.blue,
              barWidth: 3,
              dotData: FlDotData(
                show: true,
                checkToShowDot: (spot, barData) {
                  return spot.x == 0;
                },
                getDotPainter: (spot, percent, bar, index) {
                  return FlDotCirclePainter(
                    radius: 5,
                    color: Colors.blue,
                    strokeWidth: 2,
                    strokeColor: Colors.white,
                  );
                },
              ),
            ),
            LineChartBarData(
              spots: _spots('temperature'),
              isCurved: true,
              color: Colors.redAccent,
              barWidth: 3,
              dotData: FlDotData(
                show: true,
                checkToShowDot: (spot, barData) {
                  return spot.x == 0;
                },
                getDotPainter: (spot, percent, bar, index) {
                  return FlDotCirclePainter(
                    radius: 5,
                    color: Colors.redAccent,
                    strokeWidth: 2,
                    strokeColor: Colors.white,
                  );
                },
              ),
            ),
          ],
        ),
      ),
    );
  }
}

// ───────────── HOME ─────────────
class MyHomePage extends StatefulWidget {
  const MyHomePage({super.key, required this.title});
  final String title;

  @override
  State<MyHomePage> createState() => _MyHomePageState();
}

class _MyHomePageState extends State<MyHomePage> {
  final supabase = Supabase.instance.client;

  List<Map<String, dynamic>> _readings = [];
  bool _isLoading = true;
  String? _error;
  StreamSubscription? _subscription;

  @override
  void initState() {
    super.initState();
    _fetchInitial();
    _listenRealtime();
  }

  Future<void> _fetchInitial() async {
    try {
      final data = await supabase
          .from('wateryquality')
          .select('*')
          .order('id', ascending: false) // newest first
          .limit(10);

      setState(() {
        _readings = data.reversed.toList(); // make it oldest → newest
        _isLoading = false;
      });
    } catch (e) {
      setState(() {
        _error = e.toString();
        _isLoading = false;
      });
    }
  }

  void _listenRealtime() {
    _subscription = supabase
        .from('wateryquality')
        .stream(primaryKey: ['id'])
        .listen((data) {
          if (data.isNotEmpty) {
            // Sort ascending (old → new)
            data.sort((a, b) => a['id'].compareTo(b['id']));

            // Take LAST 10 items
            final last10 = data.length > 10
                ? data.sublist(data.length - 10)
                : data;

            setState(() {
              _readings = last10;
              _isLoading = false;
            });
          }
        });
  }

  double _parseDouble(dynamic value) {
    return double.tryParse(value.toString()) ?? 0;
  }

  @override
  void dispose() {
    _subscription?.cancel();
    super.dispose();
  }

  String _getStatus(String sensor, double value) {
    if (sensor == "pH") {
      if (value < 3) return "Highly acidic";
      if (value < 6) return "Acidic";
      if (value <= 8) return "Neutral - Safe";
      if (value <= 11) return "Alkaline";
      return "Highly alkaline";
    }
    if (sensor == "Salinity") {
      if (value < 10) return "Fresh water";
      if (value < 35) return "Brackish";
      return "Salt water";
    }
    if (sensor == "Temperature") {
      if (value < 15) return "Cold";
      if (value < 30) return "Normal";
      return "Hot";
    }
    return "Unknown";
  }

  Color _getProgressColor(String sensor, double value) {
    if (sensor == "pH") {
      return (value < 6 || value > 8) ? Colors.redAccent : Colors.green;
    }
    if (sensor == "Salinity") {
      return value > 35 ? Colors.redAccent : Colors.green;
    }
    if (sensor == "Temperature") {
      return (value < 15 || value > 30) ? Colors.redAccent : Colors.green;
    }
    return Colors.blue;
  }

  Widget _buildSensorCard(String title, double value, double max) {
    double percentage = (value / max).clamp(0.0, 1.0);
    Color color = _getProgressColor(title, value);

    return Container(
      margin: const EdgeInsets.symmetric(vertical: 12),
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(20),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withValues(alpha: 0.05),
            blurRadius: 10,
          ),
        ],
      ),
      child: Row(
        children: [
          TweenAnimationBuilder<double>(
            tween: Tween(begin: 0, end: percentage),
            duration: const Duration(milliseconds: 800),
            builder: (_, val, __) {
              return CustomPaint(
                painter: HalfCirclePainter(val, color),
                child: const SizedBox(width: 80, height: 80),
              );
            },
          ),
          const SizedBox(width: 20),
          Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                title,
                style: const TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                ),
              ),
              Text(_getStatus(title, value)),
              Text(
                value.toStringAsFixed(1),
                style: TextStyle(color: color, fontWeight: FontWeight.bold),
              ),
            ],
          ),
        ],
      ),
    );
  }

  Widget _legendItem(Color color, String text) {
    return Row(
      children: [
        Container(width: 12, height: 12, color: color),
        const SizedBox(width: 6),
        Text(text),
      ],
    );
  }

  @override
  Widget build(BuildContext context) {
    final latest = _readings.isNotEmpty ? _readings.last : null;

    return Scaffold(
      appBar: AppBar(title: Text(widget.title)),
      body: Container(
        color: const Color(0xFFF2F2F7),
        child: _isLoading
            ? const Center(child: CircularProgressIndicator())
            : _error != null
            ? Center(child: Text(_error!))
            : latest == null
            ? const Center(child: Text("No data"))
            : SingleChildScrollView(
                padding: const EdgeInsets.all(20),
                child: Column(
                  children: [
                    _buildSensorCard(
                      "pH",
                      _parseDouble(latest['phSensor']),
                      14,
                    ),
                    _buildSensorCard(
                      "Salinity",
                      _parseDouble(latest['salinity']),
                      100,
                    ),
                    _buildSensorCard(
                      "Temperature",
                      _parseDouble(latest['temperature']),
                      100,
                    ),

                    const SizedBox(height: 30),

                    const Align(
                      alignment: Alignment.centerLeft,
                      child: Text(
                        "Water Quality History",
                        style: TextStyle(
                          fontSize: 20,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                    ),

                    const SizedBox(height: 10),

                    Row(
                      mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                      children: [
                        _legendItem(Colors.green, "pH"),
                        _legendItem(Colors.blue, "Salinity"),
                        _legendItem(Colors.redAccent, "Temp"),
                      ],
                    ),

                    const SizedBox(height: 10),

                    MultiSensorGraph(readings: _readings),
                  ],
                ),
              ),
      ),
    );
  }
}
