import 'package:flutter_test/flutter_test.dart';

import 'package:run_world_cup/app.dart';

void main() {
  testWidgets('Home placeholder shows app branding', (WidgetTester tester) async {
    await tester.pumpWidget(const RunWorldCupApp());

    expect(find.text('RUN WORLD CUP'), findsOneWidget);
    expect(find.text('Every kilometer helps your country win.'), findsOneWidget);
  });
}
