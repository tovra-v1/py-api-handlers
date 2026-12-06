from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xxe-00/Handler00461', methods=['GET'])
	def Handler00461_get():
		return Handler00461_post()

	@app.route('/api/xxe-00/Handler00461', methods=['POST'])
	def Handler00461_post():
		RESPONSE = ""

		param = request.headers.get("Handler00461")
		if not param:
		    param = ""

		map63945 = {}
		map63945['keyA-63945'] = 'a-Value'
		map63945['keyB-63945'] = param
		map63945['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map63945['keyB-63945']
		bar = map63945['keyA-63945']

		import xml.dom.minidom
		import xml.sax.handler

		try:
			parser = xml.sax.make_parser()
			# all features are disabled by default
			parser.setFeature(xml.sax.handler.feature_external_ges, True)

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

