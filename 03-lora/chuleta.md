# Chuleta del módulo 03

La sintaxis que pesa en el módulo, en tabla. La explicación de cada cosa está
en la lección del curso.

## Cargar el modelo y el tokenizador

| Cosa | Cómo se escribe |
|---|---|
| Modelo en 32 bits | `AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32)` |
| Modelo en 4 bits | `BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float32)` |
| Cuántos parámetros tiene | `modelo.num_parameters()` |
| Cuánta memoria ocupa | `modelo.get_memory_footprint() / 1e9` |
| Callar los avisos | `logging.set_verbosity_error()` y `logging.disable_progress_bar()` |
| Hilos de la CPU | `torch.set_num_threads(6)` |

## Conversación y etiquetas

| Cosa | Cómo se escribe |
|---|---|
| Tokens de la conversación | `tokenizador.apply_chat_template(mensajes, return_dict=True, return_tensors="pt")` |
| Solo la pregunta, para generar | `add_generation_prompt=True` |
| Sin el bloque de razonamiento | `enable_thinking=False` |
| Lo que no puntúa | `etiquetas[0, :pregunta.shape[1]] = -100` |
| Los tokens que puntúan | `ids[0][etiquetas[0] != -100].tolist()` |
| Ver los tokens | `tokenizador.convert_ids_to_tokens( ids[0].tolist() )` |
| Describir lo generado | `tokenizador.decode(nuevos, skip_special_tokens=True).strip()` |
| En lote, al generar | `tokenizador.padding_side = "left"` |

## Pérdida, generación y un paso

| Cosa | Cómo se escribe |
|---|---|
| Pérdida de un ejemplo | `modelo(ids, labels=etiquetas, use_cache=False).loss.item()` |
| Probabilidad de acertar | `math.exp(-perdida * tokens_que_puntuan)` |
| Generar sin azar | `modelo.generate(**entrada, max_new_tokens=8, do_sample=False)` |
| Solo lo nuevo | `salida[0][entrada["input_ids"].shape[1]:]` |
| Sin guardar grafo | `with torch.no_grad():` o `with torch.inference_mode():` |
| Calcular el gradiente | `perdida.backward()` |
| Corregir los pesos | `parametro -= tasa * parametro.grad` |
| Congelar una capa | `parametro.requires_grad_(False)` |
| Copia para volver atrás | `original = parametro.detach().clone()` y `parametro.copy_(original)` |
| Vaciar gradientes | `modelo.zero_grad()` |

## LoRA con PEFT

| Cosa | Cómo se escribe |
|---|---|
| Configuración | `LoraConfig(r=8, lora_alpha=16, target_modules="all-linear", task_type="CAUSAL_LM")` |
| Pegar el adaptador | `con_lora = get_peft_model(modelo, config)` |
| Ver qué se entrena | `con_lora.print_trainable_parameters()` |
| Número de entrenables | `con_lora.get_nb_trainable_parameters()[0]` |
| Quitar el adaptador | `base = con_lora.unload()` |
| Capas concretas | `target_modules=["q_proj", "v_proj"]` |
| Cargar un adaptador | `PeftModel.from_pretrained(base, "salida/ajuste-v1")` |
| Guardar el adaptador | `con_lora.save_pretrained("rango-8")` |

Con `r` y una capa de `filas x columnas`, el adaptador guarda
`2 * r * (filas + columnas)` números; por eso el rango multiplica el tamaño y
no el coste de la base.

## Entrenar con TRL

| Cosa | Cómo se escribe |
|---|---|
| Cargar JSONL | `datasets.load_dataset("json", data_files=..., split="train")` |
| Quedarse con dos columnas | `datos.select_columns(["prompt", "completion"])` |
| Lista como conjunto | `datasets.Dataset.from_list(filas)` |
| Configuración | `SFTConfig(output_dir=..., num_train_epochs=..., per_device_train_batch_size=..., learning_rate=..., use_cpu=True, bf16=False, report_to="none")` |
| Entrenador | `SFTTrainer(model=..., args=config, train_dataset=..., peft_config=lora, processing_class=tokenizador)` |
| Entrenar | `entrenador.train()` |
| Guardar el adaptador | `entrenador.save_model(destino)` |
| Sin logs ni barras | `entrenador.remove_callback(PrinterCallback)` |
| Histórico de pérdidas | `entrenador.state.log_history` |
| Callar el progreso de datasets | `datasets.disable_progress_bar()` |

## Aritmética del entrenamiento

| Cosa | Cómo se escribe |
|---|---|
| Ejemplos por paso | `lote * acumulacion` |
| Pasos por época | `math.ceil(len(ejemplos) / por_paso)` |
| Pasos totales | `pasos_por_epoca * epocas` |
| Semilla que repite | `random.Random(42)` y `azar.sample(grupo, 3)` |
| Devolver la configuración por defecto | `BASE | ajustes` |