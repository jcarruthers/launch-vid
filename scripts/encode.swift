// encode <framesDir> <audio.wav or -> <out.mp4> <w> <h> <bits per second> <frames>   H.264 High + AAC with the Mac's own encoder. Files named 0043_1 ... are blended into frame 0043.
import AVFoundation
import ImageIO
let a=CommandLine.arguments,dir=a[1],W=Int(a[4])!,H=Int(a[5])!,N=Int(a[7])!,sound=a[2] != "-",url=URL(fileURLWithPath:a[3]);try? FileManager.default.removeItem(at:url)
let w=try AVAssetWriter(outputURL:url,fileType:.mp4);w.shouldOptimizeForNetworkUse=true
let v=AVAssetWriterInput(mediaType:.video,outputSettings:[AVVideoCodecKey:AVVideoCodecType.h264,AVVideoWidthKey:W,AVVideoHeightKey:H,
 AVVideoColorPropertiesKey:[AVVideoColorPrimariesKey:AVVideoColorPrimaries_ITU_R_709_2,AVVideoTransferFunctionKey:AVVideoTransferFunction_ITU_R_709_2,AVVideoYCbCrMatrixKey:AVVideoYCbCrMatrix_ITU_R_709_2],
 AVVideoCompressionPropertiesKey:[AVVideoAverageBitRateKey:Int(a[6])!,AVVideoProfileLevelKey:AVVideoProfileLevelH264HighAutoLevel,AVVideoMaxKeyFrameIntervalKey:30,AVVideoExpectedSourceFrameRateKey:30]])
let ad=AVAssetWriterInputPixelBufferAdaptor(assetWriterInput:v,sourcePixelBufferAttributes:[kCVPixelBufferPixelFormatTypeKey as String:kCVPixelFormatType_32BGRA,kCVPixelBufferWidthKey as String:W,kCVPixelBufferHeightKey as String:H])
let au=AVAssetWriterInput(mediaType:.audio,outputSettings:[AVFormatIDKey:kAudioFormatMPEG4AAC,AVSampleRateKey:48000,AVNumberOfChannelsKey:2,AVEncoderBitRateKey:256000])
v.expectsMediaDataInRealTime=false;au.expectsMediaDataInRealTime=false;w.add(v);if sound{w.add(au)};w.startWriting();w.startSession(atSourceTime:.zero)
let cs=CGColorSpace(name:CGColorSpace.itur_709)!,srgb=CGColorSpace(name:CGColorSpace.sRGB)!;_ = cs
func load(_ n:String,_ p:UnsafeMutableRawPointer,_ bpr:Int)->Bool{let u=URL(fileURLWithPath:"\(dir)/\(n).jpg");guard let s=CGImageSourceCreateWithURL(u as CFURL,nil),let im=CGImageSourceCreateImageAtIndex(s,0,nil) else{return false}
 let c=CGContext(data:p,width:W,height:H,bitsPerComponent:8,bytesPerRow:bpr,space:srgb,bitmapInfo:CGImageAlphaInfo.noneSkipFirst.rawValue|CGBitmapInfo.byteOrder32Little.rawValue)!;c.draw(im,in:CGRect(x:0,y:0,width:W,height:H));return true}
let g=DispatchGroup()
if sound{let asset=AVURLAsset(url:URL(fileURLWithPath:a[2])),tr=asset.tracks(withMediaType:.audio)[0],rd=try AVAssetReader(asset:asset),ro=AVAssetReaderTrackOutput(track:tr,outputSettings:[AVFormatIDKey:kAudioFormatLinearPCM,AVLinearPCMBitDepthKey:16,AVLinearPCMIsFloatKey:false,AVLinearPCMIsBigEndianKey:false,AVLinearPCMIsNonInterleaved:false]);rd.add(ro);rd.startReading()
 g.enter();au.requestMediaDataWhenReady(on:DispatchQueue(label:"a")){_ = rd;while au.isReadyForMoreMediaData{if let b=ro.copyNextSampleBuffer(){au.append(b)}else{au.markAsFinished();g.leave();return}}}}
var i=0,blended=0
g.enter();v.requestMediaDataWhenReady(on:DispatchQueue(label:"v")){while v.isReadyForMoreMediaData{
 if i>=N{v.markAsFinished();g.leave();return}
 autoreleasepool{var pb:CVPixelBuffer?;CVPixelBufferPoolCreatePixelBuffer(nil,ad.pixelBufferPool!,&pb);let b=pb!;for(k,x)in[(kCVImageBufferColorPrimariesKey,kCVImageBufferColorPrimaries_ITU_R_709_2),(kCVImageBufferTransferFunctionKey,kCVImageBufferTransferFunction_ITU_R_709_2),(kCVImageBufferYCbCrMatrixKey,kCVImageBufferYCbCrMatrix_ITU_R_709_2)]{CVBufferSetAttachment(b,k,x,.shouldPropagate)};CVPixelBufferLockBaseAddress(b,[]);let p=CVPixelBufferGetBaseAddress(b)!,bpr=CVPixelBufferGetBytesPerRow(b),n=String(format:"%04d",i)
  if !load(n,p,bpr){print("missing",n);exit(1)}
  if FileManager.default.fileExists(atPath:"\(dir)/\(n)_1.jpg"){blended+=1;let len=bpr*H;var acc=[UInt16](repeating:0,count:len);let q=p.assumingMemoryBound(to:UInt8.self);var c:UInt16=0
   var j=0;while j==0||FileManager.default.fileExists(atPath:"\(dir)/\(n)_\(j).jpg"){if j>0{_=load("\(n)_\(j)",p,bpr)};acc.withUnsafeMutableBufferPointer{z in for k in 0..<len{z[k]&+=UInt16(q[k])}};c+=1;j+=1}
   acc.withUnsafeBufferPointer{z in for k in 0..<len{q[k]=UInt8((z[k]&+c/2)/c)}}}
  CVPixelBufferUnlockBaseAddress(b,[]);if !ad.append(b,withPresentationTime:CMTime(value:CMTimeValue(i),timescale:30)){print("append failed",w.error as Any);exit(1)}}
 i+=1}}
g.wait();let d=DispatchSemaphore(value:0);w.finishWriting{d.signal()};d.wait();print(a[3].split(separator:"/").last!,w.status == .completed ? "ok":"failed \(String(describing:w.error))","blurred frames:",blended)
