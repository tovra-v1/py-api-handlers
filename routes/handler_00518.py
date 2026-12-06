from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00518', methods=['GET'])
	def Handler00518_get():
		return Handler00518_post()

	@app.route('/api/pathtraver-00/Handler00518', methods=['POST'])
	def Handler00518_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00518")
		
		if headers:
			param = headers[0]

		map10307 = {}
		map10307['keyA-10307'] = 'a-Value'
		map10307['keyB-10307'] = param
		map10307['keyC'] = 'another-Value'
		bar = map10307['keyB-10307']

		import helpers.utils

		fileName = None
		fd = None

		if '../' in bar:
			RESPONSE += (
				'File name must not include \'../\''
			)
			return RESPONSE

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
			fd = open(fileName, 'rb')
			RESPONSE += (
				f'The beginning of file: \'{escape_for_html(fileName)}\' is:\n\n'
				f'{escape_for_html(fd.read(1000).decode('utf-8'))}'
			)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{{escape_for_html(fileName)}}\': '
				f'{escape_for_html(e.strerror)}'
			)
		finally:
			try:
				if fd is not None:
					fd.close()
			except IOError:
				pass # "// we tried..."

		return RESPONSE

