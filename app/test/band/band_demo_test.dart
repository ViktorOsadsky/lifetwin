import 'dart:io';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:lifesim/band/band_demo_data.dart';
import 'package:lifesim/band/band_file.dart';
import 'package:lifesim/band/band_store.dart';

const _bundlePath = '../demo/band/band-two-weeks-demo.json';

String _iso(DateTime d) => d.toIso8601String().substring(0, 10);

void main() {
  final bundle = parseBandFile(
    Uint8List.fromList(File(_bundlePath).readAsBytesSync()),
  );

  group('the bundle demo/band/band-two-weeks-demo.json', () {
    test('holds only yesterday (2026-10-24), synthetic and parseable', () {
      expect(bundle, hasLength(1));
      expect(bundle.single.day, '2026-10-24');
      expect(bundle.single.synthetic, isTrue);
    });

    test('imports into a store clocked the day after', () {
      final last = bundle.last.date;
      final store = BandStore(
        StubBandClient(),
        now: () => DateTime(last.year, last.month, last.day + 1, 9),
      );
      expect(store.importReports(bundle), isTrue);
      expect(store.fileReports, hasLength(1));
      expect(store.demo, isTrue);
    });

    test('is the same data the app ships (templates match the bundle)', () {
      final last = bundle.last.date;
      final app = bandDemoReports(
        DateTime(last.year, last.month, last.day + 1),
      );
      expect(
        [for (final r in app) r.contentKey],
        [for (final r in bundle) r.contentKey],
      );
    });
  });

  group('realism', () {
    test('the day is plausible and its hourly rows add up to the totals', () {
      final r = bundle.single;
      expect(r.steps, inInclusiveRange(3500, 9500));
      expect(r.longestSittingMinutes, inInclusiveRange(30, 140));
      expect(r.transitions, inInclusiveRange(8, 40));
      int sum(String k) => r.hourly.fold(0, (a, h) => a + h[k]!);
      expect(sum('steps'), r.steps);
      expect(sum('sitting_lying_min'), r.postures['sitting_or_lying']);
      expect(sum('standing_min'), r.postures['standing']);
      expect(
        sum('walking_min'),
        r.postures['walking_light']! + r.postures['walking_moderate']!,
      );
      expect(sum('not_worn_min'), r.postures['not_worn']);
    });
  });

  group('the built-in recorded demo', () {
    test('shows only yesterday, so no weekly estimate is offered', () {
      final store = BandStore(
        StubBandClient(),
        now: () => DateTime(2026, 10, 25, 15),
      )..setDemo(true);
      expect(store.demoOnly, isTrue);
      expect(store.live, isFalse);
      expect([for (final r in store.fileReports) r.day], ['2026-10-24']);
      final week = store.week();
      expect(week.days.map((d) => d.date.day), [18, 19, 20, 21, 22, 23, 24]);
      expect(week.hasEstimate, isFalse);
      expect(store.today.steps, greaterThan(3000));
    });

    test('the one day is yesterday, never in the future', () {
      for (final now in [
        DateTime(2026, 10, 25, 0, 0, 1),
        DateTime(2026, 10, 25, 23, 59, 59),
        DateTime(2026, 3, 1, 12),
        DateTime(2028, 3, 1, 12), // after a leap day
        DateTime(2026, 11, 2, 0, 30), // just after the US clock change
        DateTime(2027, 1, 1, 8),
        DateTime(2030, 6, 15, 17),
      ]) {
        final reports = bandDemoReports(now);
        final yesterday = DateTime(now.year, now.month, now.day - 1);
        expect(
          [for (final r in reports) r.day],
          [_iso(yesterday)],
          reason: '$now',
        );
        final store = BandStore(StubBandClient(), now: () => now)
          ..setDemo(true);
        expect(
          store.fileReports.every((r) => r.day.compareTo(_iso(now)) < 0),
          isTrue,
          reason: '$now',
        );
        expect(
          BandStore(StubBandClient(), now: () => now).importReports(reports),
          isTrue,
          reason: 'no future-date, coverage or export-time error at $now',
        );
      }
    });
  });
}
