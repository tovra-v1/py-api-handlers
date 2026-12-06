from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xxe-00/Handler01024', methods=['GET'])
	def Handler01024_get():
		return Handler01024_post()

	@app.route('/api/xxe-00/Handler01024', methods=['POST'])
	def Handler01024_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		map64422 = {}
		map64422['keyA-64422'] = 'a-Value'
		map64422['keyB-64422'] = param
		map64422['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map64422['keyB-64422']
		bar = map64422['keyA-64422']

		import xml.dom.minidom
		import xml.sax.handler

		try:
			parser = xml.sax.make_parser()
			# all features are disabled by default

			doc = xml.dom.minidom.parseString(bar, parser)

			out = ''
			processing = [doc.documentElement]
			while processing:
				e = processing.pop(0)
				if e.nodeType == xml.dom.Node.TEXT_NODE:
					out += e.data
				else:
					processing[:0] = e.childNodes

			RESPONSE += (
				f'Your XML doc results are: <br>{escape_for_html(out)}'
			)
		except:
			RESPONSE += (
				f'There was an error reading your XML doc:<br>{escape_for_html(bar)}'
			)

		return RESPONSE

