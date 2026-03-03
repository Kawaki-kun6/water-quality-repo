import 'dart:async';
import 'dart:io';

import 'package:connectivity_plus/connectivity_plus.dart';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:supabase_flutter/supabase_flutter.dart';
import 'package:flutter/services.dart'; // for locking orientation

const supabaseUrl = 'https://wgpkladxowmirmubsrkv.supabase.co';
const supabaseAnonKey =
    'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6IndncGtsYWR4b3dtaXJtdWJzcmt2Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjcyNjM4NTMsImV4cCI6MjA4MjgzOTg1M30.ETowKepKn5IjLC8yvNwkVWvIMrBxuZVlBrEsoNfs0yE';

// ───────────── MAIN ─────────────
void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Supabase.initialize(url: supabaseUrl, anonKey: supabaseAnonKey);

  // Lock orientation to portrait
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

// ───────────── HALF CIRCLE PAINTER ─────────────
class HalfCirclePainter extends CustomPainter {
  final double progress; // 0.0 to 1.0
  final Color color; // Dynamic progress color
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
  int _currentIndex = 0;
  StreamSubscription? _subscription;

  @override
  void initState() {
    super.initState();
    _fetchData();

    _subscription = supabase
        .from('wateryquality')
        .stream(primaryKey: ['id'])
        .listen((data) {
          setState(() {
            _readings = data;
            _isLoading = false;
            if (_currentIndex >= _readings.length) {
              _currentIndex = _readings.isEmpty ? 0 : _readings.length - 1;
            }
          });
        });
  }

  double _parseDouble(dynamic value) {
    return double.tryParse(value.toString()) ?? 0;
  }

  Future<void> _fetchData() async {
    try {
      final response = await supabase
          .from('wateryquality')
          .select('*')
          .order('id', ascending: true);

      setState(() {
        _readings = response;
        _isLoading = false;
      });
    } catch (e) {
      setState(() {
        _error = e.toString();
        _isLoading = false;
      });
    }
  }

  @override
  void dispose() {
    _subscription?.cancel();
    super.dispose();
  }

  // ───────────── Status & Color Logic ─────────────
  String _getStatus(String sensor, double value) {
    if (sensor == "pH") {
      if (value < 3) return "Highly acidic - Can burn skin";
      if (value < 6) return "Acidic";
      if (value <= 8) return "Neutral - Safe";
      if (value <= 11) return "Alkaline";
      return "Highly alkaline - Dangerous";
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
      if (value < 6 || value > 8) return Colors.redAccent;
      return Colors.green;
    }
    if (sensor == "Salinity") {
      if (value > 35) return Colors.redAccent;
      return Colors.green;
    }
    if (sensor == "Temperature") {
      if (value < 15 || value > 30) return Colors.redAccent;
      return Colors.green;
    }
    return Colors.blue;
  }

  Widget _buildSensorCard({
    required String title,
    required double value,
    required double max,
  }) {
    double percentage = (value / max).clamp(0.0, 1.0);
    String description = _getStatus(title, value);
    Color progressColor = _getProgressColor(title, value);

    return Container(
      width: double.infinity,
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
            tween: Tween<double>(begin: 0, end: percentage),
            duration: const Duration(milliseconds: 800),
            curve: Curves.easeOut,
            builder: (context, animatedPercentage, child) {
              return CustomPaint(
                painter: HalfCirclePainter(animatedPercentage, progressColor),
                child: const SizedBox(width: 80, height: 80),
              );
            },
          ),
          const SizedBox(width: 20),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  title,
                  style: const TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.bold,
                  ),
                ),
                const SizedBox(height: 8),
                Text(
                  description,
                  style: TextStyle(fontSize: 16, color: Colors.grey.shade700),
                ),
                const SizedBox(height: 4),
                Text(
                  value.toStringAsFixed(1),
                  style: TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.bold,
                    color: progressColor,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(widget.title),
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh),
            tooltip: 'Refresh',
            onPressed: () {
              setState(() {
                _isLoading = true;
              });
              _fetchData();
            },
          ),
        ],
      ),
      body: Container(
        color: const Color(0xFFF2F2F7),
        child: _isLoading
            ? const Center(child: CircularProgressIndicator())
            : _error != null
            ? Center(child: Text(_error!))
            : _readings.isEmpty
            ? const Center(child: Text("No data"))
            : SingleChildScrollView(
                padding: const EdgeInsets.all(20),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    // ───────────── Sensor Cards ─────────────
                    _buildSensorCard(
                      title: "pH",
                      value: _parseDouble(_readings[_currentIndex]['phSensor']),
                      max: 14,
                    ),
                    _buildSensorCard(
                      title: "Salinity",
                      value: _parseDouble(_readings[_currentIndex]['salinity']),
                      max: 100,
                    ),
                    _buildSensorCard(
                      title: "Temperature",
                      value: _parseDouble(
                        _readings[_currentIndex]['temperature'],
                      ),
                      max: 100,
                    ),

                    const SizedBox(height: 30),

                    // ───────────── Explanatory Content ─────────────
                    const Text(
                      "pH",
                      style: TextStyle(
                        fontSize: 20,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                    const SizedBox(height: 8),
                    const Text(
                      "pH measures how acidic or alkaline water is. "
                      "A pH of 7 is neutral, below 7 is acidic, and above 7 is alkaline. "
                      "Maintaining proper pH is important for water quality and the health of aquatic life.",
                      style: TextStyle(fontSize: 16),
                    ),
                    const SizedBox(height: 20),

                    const Text(
                      "Salinity",
                      style: TextStyle(
                        fontSize: 20,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                    const SizedBox(height: 8),
                    const Text(
                      "Salinity indicates the amount of salt in water. "
                      "Freshwater has low salinity, seawater has high salinity. "
                      "Monitoring salinity is important for aquaculture, irrigation, and drinking water safety.",
                      style: TextStyle(fontSize: 16),
                    ),
                    const SizedBox(height: 20),

                    const Text(
                      "Temperature",
                      style: TextStyle(
                        fontSize: 20,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                    const SizedBox(height: 8),
                    const Text(
                      "Water temperature affects chemical reactions, oxygen levels, and aquatic life. "
                      "Maintaining an optimal temperature is crucial for fish health, plant growth, and water system efficiency.",
                      style: TextStyle(fontSize: 16),
                    ),

                    const SizedBox(height: 50), // extra padding at bottom
                  ],
                ),
              ),
      ),
      bottomNavigationBar: _readings.isEmpty
          ? null
          : Container(
              color: const Color(0xFFF2F2F7),
              padding: const EdgeInsets.fromLTRB(20, 10, 20, 25),
              child: Row(
                children: [
                  Expanded(
                    child: ElevatedButton(
                      onPressed: _currentIndex > 0
                          ? () => setState(() => _currentIndex--)
                          : null,
                      style: ElevatedButton.styleFrom(
                        backgroundColor: Colors.white,
                        foregroundColor: Colors.black,
                        elevation: 0,
                        shape: RoundedRectangleBorder(
                          borderRadius: BorderRadius.circular(20),
                        ),
                      ),
                      child: const Text("Previous"),
                    ),
                  ),
                  const SizedBox(width: 15),
                  Expanded(
                    child: ElevatedButton(
                      onPressed: _currentIndex < _readings.length - 1
                          ? () => setState(() => _currentIndex++)
                          : null,
                      style: ElevatedButton.styleFrom(
                        backgroundColor: Colors.blueAccent,
                        foregroundColor: Colors.white,
                        elevation: 0,
                        shape: RoundedRectangleBorder(
                          borderRadius: BorderRadius.circular(20),
                        ),
                      ),
                      child: const Text("Next"),
                    ),
                  ),
                ],
              ),
            ),
    );
  }
}
