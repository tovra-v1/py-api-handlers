from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00662', methods=['GET'])
	def Handler00662_get():
		return Handler00662_post()

	@app.route('/api/pathtraver-01/Handler00662', methods=['POST'])
	def Handler00662_post():
		RESPONSE = ""

		param = request.args.get("Handler00662")
		if not param:
			param = ""

		map17035 = {}
		map17035['keyA-17035'] = 'a-Value'
		map17035['keyB-17035'] = param
		map17035['keyC'] = 'another-Value'
		bar = map17035['keyB-17035']

		import helpers.utils

		fileName = None
		fd = None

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

