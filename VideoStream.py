import cv2

class VideoStream:
	def __init__(self, filename):
		self.filename = filename
		try:
			self.file = open(filename, 'rb')
		except:
			raise IOError

		self.cap = cv2.VideoCapture(filename)
		self.frameNum = 0
		self.buffer = bytearray()
		
	def nextFrame(self):
		"""Get next frame."""
		# data = self.file.read(5) # Get the framelength from the first 5 bits
		# if data: 
		# 	framelength = int(data)
							
		# 	# Read the current frame
		# 	data = self.file.read(framelength)
		# 	self.frameNum += 1
		# return data
		
		# temp = self.file.read(5)
		# if temp:
		# 	if temp[:2] == b'\xff\xd8':
		# 		self.buffer.extend(temp)

		# 	while True:
		# 		byte = self.file.read(1)
				
		# 		self.buffer.extend(byte)

		# 		if len(self.buffer) >= 2 and self.buffer[-2:] == b'\xff\xd9':
		# 			frame = bytes(self.buffer)
		# 			self.buffer = bytearray()
		# 			self.frameNum += 1
		# 			return frame
		# 	else:
		# 		framelength = int(temp)

		# 		data = self.file.read(framelength)
		# 		self.frameNum += 1

		# 	return data		

		ret, frame = self.cap.read()
		if ret:
			frame = cv2.resize(frame, (1920, 1080))

			encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), 50]
			_, encimg = cv2.imencode('.jpeg', frame, encode_param)

			self.frameNum += 1
			return encimg.tobytes()
		return None
		
	def frameNbr(self):
		"""Get frame number."""
		return self.frameNum
	
	