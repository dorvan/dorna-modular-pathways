// parity_check.zig, verifica la fixture arithmetic.tsv (574 righe)
// per le funzioni aritmetiche del nucleo deterministico NumPath.
// La fixture e' incorporata a compile-time con @embedFile (stessa
// tecnica di verify.rs con include_str!): il file depositato
// la copia locale arithmetic_fixture.tsv (byte-identica a ../../arithmetic.tsv) incorporata.
// Uso: zig run parity_check.zig     (o: zig build-exe parity_check.zig)
// Nessuna dipendenza esterna (solo std).
const std = @import("std");

const fixture = @embedFile("arithmetic_fixture.tsv");

fn dr9(x: i64) i64 {
    // DR9: radice digit ale di |x|; il segnaposto e' 9 (anche per x = 0).
    var n = if (x < 0) -x else x;
    if (n == 0) return 9;
    while (n > 9) n = @divTrunc(n, 10) + @mod(n, 10);
    return if (n == 0) 9 else n;
}

fn dr9Canon(x: i64) i64 {
    // dr9Canon: |x| mod 9 con rappresentante 0..8.
    const a = if (x < 0) -x else x;
    return @mod(a, 9);
}

fn fibMod9(n: usize) i64 {
    // fib(0)=0, fib(1)=1; iterazione mod 9.
    if (n == 0) return 0;
    var a: i64 = 0;
    var b: i64 = 1;
    var i: usize = 1;
    while (i < n) : (i += 1) {
        const t = @mod(a + b, 9);
        a = b;
        b = t;
    }
    return b;
}

fn pisano24(n: usize) i64 {
    // Periodo di Pisano mod 9 = 24: la tabella e' fib(i) mod 9, i = 0..23.
    return fibMod9(n);
}

pub fn main() !void {
    var seen: usize = 0;
    var diff: usize = 0;
    var bad: usize = 0;
    var it = std.mem.splitScalar(u8, fixture, '\n');
    while (it.next()) |line| {
        var cols = std.mem.splitScalar(u8, line, '\t');
        const label = cols.next() orelse continue;
        const sin = cols.next() orelse continue;
        const sout = cols.next() orelse continue;
        const inp = std.fmt.parseInt(i64, sin, 10) catch continue;
        const want = std.fmt.parseInt(i64, sout, 10) catch continue;
        const got: i64 = if (std.mem.eql(u8, label, "dr9"))
            dr9(inp)
        else if (std.mem.eql(u8, label, "dr9_canon"))
            dr9Canon(inp)
        else if (std.mem.eql(u8, label, "fib_mod9"))
            fibMod9(@intCast(inp))
        else if (std.mem.eql(u8, label, "pisano24"))
            pisano24(@intCast(inp))
        else {
            bad += 1;
            continue;
        };
        seen += 1;
        if (got != want) {
            diff += 1;
            std.debug.print("MISMATCH {s} {d}: got {d} want {d}\n", .{ label, inp, got, want });
        }
    }
    std.debug.print("seen={d} mismatches={d} unknown_labels={d}\n", .{ seen, diff, bad });
    if (seen != 574 or diff != 0) return error.CheckFailed;
    std.debug.print("OK 574 vectors | arithmetic fixture parity\n", .{});
}
