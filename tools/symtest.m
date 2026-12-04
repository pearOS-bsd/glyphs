/* SPDX-License-Identifier: GPL-3.0-only
 * symtest CAR NAME [pointSize [glyphSize [weight]]] [-o OUT.rgba]: renders one symbol of a catalog through the system's CoreUI
 * (CUICatalog namedVectorGlyphWithName, the call the Control Center makes) and writes the pixels; prints what CoreUI answered.
 * Build on pearOS with the recipe in tools/build-symtest.sh. */
#import <Foundation/Foundation.h>
#import <CoreGraphics/CoreGraphics.h>
#import <objc/message.h>
#import <dlfcn.h>
#include <signal.h>
#include <unistd.h>
extern int backtrace(void **, int); extern void backtrace_symbols_fd(void *const *, int, int);
static void crashed(int sig) { void *f[48]; int n = backtrace(f, 48); char b[64]; snprintf(b, sizeof b, "symtest: signal %d, backtrace:\n", sig); write(2, b, strlen(b)); backtrace_symbols_fd(f, n, 2); _exit(1); }
int main(int argc, char **argv)
{
	signal(SIGILL, crashed); signal(SIGSEGV, crashed); signal(SIGBUS, crashed); signal(SIGTRAP, crashed); signal(SIGABRT, crashed);
	setvbuf(stdout, NULL, _IOLBF, 0);
	@autoreleasepool {
		if (argc < 3) { printf("usage: symtest CAR NAME [pointSize [glyphSize [weight]]] [-o OUT.rgba]\n"); return 2; }
		double pt = argc > 3 ? atof(argv[3]) : 32; long gs = argc > 4 ? atol(argv[4]) : 2, wt = argc > 5 ? atol(argv[5]) : 7;
		if (getenv("SYMTEST_NSIMAGE")) {   /* the AppKit path (what the Finder's toolbar uses): NSImage imageWithSystemSymbolName: and its size */
			dlopen("/System/Library/Frameworks/AppKit.framework/AppKit", RTLD_NOW);
			Class C = NSClassFromString(@"NSImage");
			for (int i = 2; i < argc; i++) {
				id im = ((id (*)(id, SEL, id, id))objc_msgSend)(C, sel_registerName("imageWithSystemSymbolName:accessibilityDescription:"), @(argv[i]), nil);
				typedef struct { double w, h; } Sz; Sz z = im ? ((Sz (*)(id, SEL))objc_msgSend)(im, sel_registerName("size")) : (Sz){ 0, 0 };
				printf("NSImage %s: %s size %.3f x %.3f\n", argv[i], im ? "found" : "NOT FOUND", z.w, z.h);
			}
			return 0;
		}
		NSString *out = nil; for (int i = 1; i + 1 < argc; i++) if (!strcmp(argv[i], "-o")) out = @(argv[i + 1]);
		if (getenv("SYMTEST_APPKIT")) printf("AppKit: %s\n", dlopen("/System/Library/Frameworks/AppKit.framework/AppKit", RTLD_NOW) ? "loaded" : dlerror());
		if (getenv("SYMTEST_APPEARANCE_NIL")) ;
		if (!dlopen("/System/Library/PrivateFrameworks/CoreUI.framework/CoreUI", RTLD_NOW)) { printf("CoreUI: %s\n", dlerror()); return 1; }
		NSError *e = nil;
		id cat = ((id (*)(id, SEL, id, NSError **))objc_msgSend)([NSClassFromString(@"CUICatalog") alloc], sel_registerName("initWithURL:error:"), [NSURL fileURLWithPath: @(argv[1])], &e);
		if (!cat) { printf("catalog: %s\n", e.description.UTF8String); return 1; }
		if (getenv("SYMTEST_NAMES")) { NSArray *im = ((id (*)(id, SEL, id))objc_msgSend)(cat, sel_registerName("imagesWithName:"), @(argv[2])); printf("imagesWithName: %lu\n", (unsigned long)im.count); for (id x in im) printf("  %s\n", [[x description] UTF8String]);}
		id g = ((id (*)(id, SEL, id, double, long, long, long, long, double, id))objc_msgSend)(cat, sel_registerName("namedVectorGlyphWithName:scaleFactor:deviceIdiom:layoutDirection:glyphSize:glyphWeight:glyphPointSize:appearanceName:"), @(argv[2]), 2.0, 0L, 0L, gs, wt, pt, getenv("SYMTEST_APPEARANCE") ? (getenv("SYMTEST_APPEARANCE")[0] ? @(getenv("SYMTEST_APPEARANCE")) : nil) : @"NSAppearanceNameDarkAqua");
		printf("%s: %s\n", argv[2], g ? "found" : "NOT FOUND");
		if (!g && getenv("SYMTEST_NAMES")) { NSArray *n = ((id (*)(id, SEL))objc_msgSend)(cat, sel_registerName("allImageNames")); printf("%lu names, first: %s\n", (unsigned long)n.count, n.count ? [n[0] UTF8String] : ""); }
		if (!g) return 1;
		CGFloat k[4] = { 1, 1, 1, 1 }; CGColorSpaceRef cs = CGColorSpaceCreateDeviceRGB(); CGColorRef tint = CGColorCreate(cs, k);
		CGImageRef img = ((CGImageRef (*)(id, SEL, id, double, CGSize))objc_msgSend)(g, sel_registerName("rasterizeImageWithTintColor:usingScaleFactor:forTargetSize:"), (__bridge id)tint, 2.0, CGSizeMake(pt, pt));
		if (!img) { printf("no image\n"); return 1; }
		size_t w = CGImageGetWidth(img), h = CGImageGetHeight(img);
		printf("image %zux%zu\n", w, h);
		if (out) {   /* raw RGBA (premultiplied), w and h as two 32-bit words first; tools/rgba2png.py makes a PNG */
			CGContextRef c = CGBitmapContextCreate(NULL, w, h, 8, w * 4, cs, kCGImageAlphaPremultipliedLast);
			CGContextDrawImage(c, CGRectMake(0, 0, w, h), img);
			FILE *f = fopen(out.UTF8String, "wb"); uint32_t hd[2] = { (uint32_t)w, (uint32_t)h }; fwrite(hd, 4, 2, f); fwrite(CGBitmapContextGetData(c), 4, w * h, f); fclose(f);
			printf("wrote %s\n", out.UTF8String);
		}
	}
	return 0;
}
