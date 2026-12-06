from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xxe-00/Handler00291', methods=['GET'])
	def Handler00291_get():
		return Handler00291_post()

	@app.route('/api/xxe-00/Handler00291', methods=['POST'])
	def Handler00291_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00291")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf53832 = configparser.ConfigParser()
		conf53832.add_section('section53832')
		conf53832.set('section53832', 'keyA-53832', 'a_Value')
		conf53832.set('section53832', 'keyB-53832', param)
		bar = conf53832.get('section53832', 'keyA-53832')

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

