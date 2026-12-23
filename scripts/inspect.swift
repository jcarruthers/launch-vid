import AVFoundation
import ImageIO
import UniformTypeIdentifiers
// inspect <mp4> <outdir> times...   reads the finished file, not the source frames
let a=CommandLine.arguments,mov=AVURLAsset(url:URL(fileURLWithPath:a[1])),v=mov.tracks(withMediaType:.video)[0],au=mov.tracks(withMediaType:.audio).first
let f=v.formatDescriptions[0] as! CMFormatDescription,c=CMFormatDescriptionGetMediaSubType(f)
print(a[1].split(separator:"/").last!,String(bytes:[24,16,8,0].map{UInt8((c>>$0)&255)},encoding:.ascii)!,v.naturalSize,v.nominalFrameRate,"fps video",v.timeRange.duration.seconds,"audio",au?.timeRange.duration.seconds ?? 0,"Mbps",v.estimatedDataRate/1e6)
let g=AVAssetImageGenerator(asset:mov);g.requestedTimeToleranceBefore = .zero;g.requestedTimeToleranceAfter = .zero
for t in a[3...]{let i=try g.copyCGImage(at:CMTime(value:CMTimeValue((Double(t)!*30).rounded()),timescale:30),actualTime:nil);let d=CGImageDestinationCreateWithURL(URL(fileURLWithPath:"\(a[2])/t\(String(format:"%05.2f",Double(t)!)).jpg") as CFURL,UTType.jpeg.identifier as CFString,1,nil)!;CGImageDestinationAddImage(d,i,[kCGImageDestinationLossyCompressionQuality:0.9] as CFDictionary);CGImageDestinationFinalize(d)}
