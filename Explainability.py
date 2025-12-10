import os
import numpy as np
import sys
from lime import lime_image
import shap
import torch
from torch.autograd import Variable
import saliency.core as saliency
import matplotlib.pyplot as plt
from skimage.color import rgb2gray
import matplotlib.ticker as mticker
from datetime import datetime
from Prueba.src import constants as const
from skimage.segmentation import mark_boundaries
from Prueba.src import global_variables as gv
from Prueba.src import constants as const
import tensorflow as tf
from omnixai.explainers.vision import VisionExplainer
from omnixai.visualization.dashboard import Dashboard
from torchvision import transforms,models
from omnixai.data.image import Image as OmniImage
from torchviz import make_dot
from PIL import Image
import torch.nn as nn
import time
import webbrowser
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time

#-----------------------
'''
import argparse
from pytorch_grad_cam.utils.image import (
    show_cam_on_image, deprocess_image, preprocess_image
)
from pytorch_grad_cam import GradCAM
import cv2
from pytorch_grad_cam import GuidedBackpropReLUModel
'''
#-----------------------
from captum.attr import LayerAttribution, LayerGradCam
import cv2





class explainability():
    
    
    def __init__(self,directory):
        self.directory = directory
        os.makedirs(self.directory, exist_ok=True)

    def lime(self, obs, prediction, agent):
        print("LIME")        
        print(agent)
        timestamp = datetime.now().strftime("%m%d_%H%M")
        experiment_folder = os.path.join(self.directory, 'LIME')
        os.makedirs(experiment_folder, exist_ok=True)        
        
        experiment_folder = os.path.join(experiment_folder, f'{agent}')
        os.makedirs(experiment_folder, exist_ok=True)

        # Masks folder
        masks_folder = os.path.join(experiment_folder, f'masks')
        os.makedirs(masks_folder, exist_ok=True)

        # Transform from obs to obs_rgb
        obs_scaled_01 = (obs + 1) / 2.0
        obs_gray = np.mean(obs_scaled_01, axis=-1)
        obs_rgb = np.array(lime_image.gray2rgb(obs_gray) * 255, dtype=np.uint8)
                        
        # Function to predict probabilities
        def predict_probs(obs_rgb):
            obs_scaled_01 = rgb2gray(obs_rgb / 255.0) * 2.0 - 1.0
            obs_scaled_01 = np.expand_dims(obs_scaled_01, axis=-1)
            return prediction(obs_scaled_01, deterministic=True)[0]

        # Initialize the explainer
        explainer = lime_image.LimeImageExplainer()
        explanation = explainer.explain_instance(obs_rgb, predict_probs, top_labels=5, hide_color=0, num_samples=1000)
           
        # Calculate the mask for each action
        for action_idx in range(const.NUM_ACTIONS):

            if action_idx == 0:
                temp, mask = explanation.get_image_and_mask(action_idx, positive_only=False, num_features=5, hide_rest=False)
                masked_image_0 = mark_boundaries(temp / 2 + 0.5, mask)
                            
                # Save image with mask
                plt.imshow(masked_image_0)
                plt.title("Action 1")
                mask_path_0 = os.path.join(masks_folder, f'{agent}_action{action_idx+1}_mask_{timestamp}.png')
                plt.savefig(mask_path_0)


                if agent == "dron1_0":
                    gv.path_image_lime_dron1_action0 = mask_path_0
                else:
                    gv.path_image_lime_dron2_action0 = mask_path_0

                print("action0:" + str(gv.path_image_lime_dron1_action0))
                print("action0:" + str(gv.path_image_lime_dron2_action0))

            elif action_idx == 1:
                temp, mask = explanation.get_image_and_mask(action_idx, positive_only=False, num_features=5, hide_rest=False)
                masked_image_1 = mark_boundaries(temp / 2 + 0.5, mask)
                            
                # Save image with mask
                plt.imshow(masked_image_1)
                plt.title("Action 2")
                mask_path_1 = os.path.join(masks_folder, f'{agent}_action{action_idx+1}_mask_{timestamp}.png')
                plt.savefig(mask_path_1)

                if agent == "dron1_0":
                    gv.path_image_lime_dron1_action1 = mask_path_1
                else:
                    gv.path_image_lime_dron2_action1 = mask_path_1

                print("action1:" + str(gv.path_image_lime_dron1_action1))
                print("action1:" + str(gv.path_image_lime_dron2_action1))

            elif action_idx == 2:
                temp, mask = explanation.get_image_and_mask(action_idx, positive_only=False, num_features=5, hide_rest=False)
                masked_image_2 = mark_boundaries(temp / 2 + 0.5, mask)
                            
                # Save image with mask
                plt.imshow(masked_image_2)
                plt.title("Action 3")
                mask_path_2 = os.path.join(masks_folder, f'{agent}_action{action_idx+1}_mask_{timestamp}.png')
                plt.savefig(mask_path_2)

                if agent == "dron1_0":
                    gv.path_image_lime_dron1_action2 = mask_path_2
                else:
                    gv.path_image_lime_dron2_action2 = mask_path_2

                print("action2:" + str(gv.path_image_lime_dron1_action2))
                print("action2:" + str(gv.path_image_lime_dron2_action2))

            elif action_idx == 3:
                temp, mask = explanation.get_image_and_mask(action_idx, positive_only=False, num_features=5, hide_rest=False)
                masked_image_3 = mark_boundaries(temp / 2 + 0.5, mask)
                            
                # Save image with mask
                plt.imshow(masked_image_3)
                plt.title("Action 4")
                mask_path_3 = os.path.join(masks_folder, f'{agent}_action{action_idx+1}_mask_{timestamp}.png')
                plt.savefig(mask_path_3)

                if agent == "dron1_0":
                    gv.path_image_lime_dron1_action3 = mask_path_3
                else:
                    gv.path_image_lime_dron2_action3 = mask_path_3

                print("action3:" + str(gv.path_image_lime_dron1_action3))
                print("action3:" + str(gv.path_image_lime_dron2_action3))


            plt.close()




    def shap(self,obs,prediction,agent,act):
        print("SHAP")
        print(act)
        print(obs.shape)
        timestamp = datetime.now().strftime("%m%d_%H%M%S")
        # 1 Create experiment folder
        experiment_folder1 = os.path.join(self.directory, 'SHAP')
        os.makedirs(experiment_folder1, exist_ok=True)        
        experiment_folder = os.path.join(experiment_folder1, f'{agent}_{timestamp}')
        os.makedirs(experiment_folder, exist_ok=True)

        # Convert obs into obs_rgb
        obs_scaled_01 = (obs + 1) / 2.0 # Change the range of obs from -1 a 1 to 0-1
        obs_gray = np.mean(obs_scaled_01, axis=-1) # Change to gray scale
        obs_rgb = np.array(lime_image.gray2rgb(obs_gray) * 255, dtype=np.uint8) # Change from  0-1 to 0-255

        topk = 4
        batch_size = 50
        n_evals = 10000

        # define a masker that is used to mask out partitions of the input image.
        masker_blur = shap.maskers.Image("blur(20,20)", obs_rgb.shape)

        # Explain_instance
        def predict_probs(obs_rgb):
            # From OBS_RGB to obs
            obs_scaled_01 = rgb2gray(obs_rgb / 255.0) * 2.0 - 1.0
            # Verify that obs_scaled_01 has 3D
            obs_scaled_01 = np.expand_dims(obs_scaled_01, axis=-1)
            # model.predict return the action probabilities
            return prediction(obs_scaled_01, deterministic=True)[0]
        
        class_names = [f"Action {i+1}" for i in range(const.NUM_ACTIONS)]
        # create an explainer with model and image masker
        explainer = shap.Explainer(predict_probs, masker_blur, output_names=class_names)

        #print(obs_rgb.shape)
        obs_rgb2 = np.expand_dims(obs_rgb, axis=0)
        #print(obs_rgb2.shape)

        # feed only one image
        # here we explain two images using 100 evaluations of the underlying model to estimate the SHAP values
        shap_values = explainer(
            obs_rgb2,
            max_evals=n_evals,
            batch_size=batch_size,
            outputs=shap.Explanation.argsort.flip[:topk],
        )
        
        shap_values.values = [val for val in np.moveaxis(shap_values.values[0], -1, 0)]
        
        
        print("ej de shap values\n",shap_values.values[0])#shap_values.values tiene shape (4,20,20,3) -> (acciones,alto,ancho,RGB)
        #print("ej de data values\n",shap_values.data[0]) #shap_values.data tiene shape (1,20,20,3)
        print(len(shap_values.values))
        print(len(shap_values.data))
        print("ej de base value:",shap_values.base_values)


        experiment_folder_prueba = os.path.join(experiment_folder1, f'NuevosPlots_{agent}')
        os.makedirs(experiment_folder_prueba, exist_ok=True)

        # Images: Reference: shap_values.data[0] (Original) Per class (sorted by probability!!!!): shap_values.values[0], shap_values.values[1], shap_values.values[2], shap_values.values[3]
        true_action  = np.argmax(act)
        #print(shap_values.data[0].size)
        print(true_action)
        #print(shap_values)
        print(class_names)




        shap.image_plot(
            shap_values=shap_values.values,
            pixel_values=shap_values.data[0],
            labels=shap_values.output_names,
            true_labels=[class_names[true_action]],
            show=False,
        )    



        plt.savefig(os.path.join(experiment_folder, f'shap.png'))
        if (agent=="dron1_0"):
            gv.path_image_shap_dron1 = os.path.join(experiment_folder, f'shap.png')
        else:
            gv.path_image_shap_dron2 = os.path.join(experiment_folder, f'shap.png')

        plt.clf()
        '''
        shap.force_plot(
            base_value=shap_values.base_values[0][true_action],
            shap_values=shap_values.values[true_action].flatten(), #2D o 1D
            features=shap_values.data[0].flatten(), #valores de los pixeles (mismo shape que shap_values)
            feature_names=[f"Pixel {i}" for i in range(shap_values.data[0].size)],
            show=False,
            matplotlib=True,
        )

        
        plt.savefig(os.path.join(experiment_folder_prueba,f'prueba.png'))
        if (agent=="dron1_0"):
            gv.path_image_shap_dron1_prueba = os.path.join(experiment_folder_prueba, f'prueba.png')
            #gv.path_image_shap_dron1_experimento = os.path.join(experiment_folder_prueba, f'experimento1.png')

        else:
            gv.path_image_shap_dron2_prueba = os.path.join(experiment_folder_prueba, f'prueba.png')
            #gv.path_image_shap_dron2_experimento = os.path.join(experiment_folder_prueba, f'experimento.png')
        
        '''

        pr=[]
        mismo=0
        nomismo=0
        for i in shap_values.values[true_action]:
            for j in i:
                pr.append(j[0])
                if j[0]==j[1]==j[2]:
                    mismo+=1
                else:
                    nomismo+=1
        print('comp:',mismo,nomismo)

        sublistas = [pr[i:i+20] for i in range(0, len(pr), 20)]
        sublistas=np.array(sublistas)
        print(sublistas.shape)
        print(type(shap_values))
        
        

        v=0
        f=0
        features=[]
        for i in shap_values.data[0]:
            for j in i:
                features.append(j[0])
                if j[0]==j[1]==j[2]:
                    v+=1
                else:
                    f+=1
        print('comp',v,f)
        features1 = [features[i:i+20] for i in range(0, len(features), 20)]
        features1=np.array(features1)
        print(features1)

        epsilon = 1e-6
        sublistas_con_ruido = sublistas + np.random.normal(0, epsilon, sublistas.shape)

        
        force_plot=shap.force_plot(
            base_value=shap_values.base_values[0][true_action],
            shap_values=sublistas_con_ruido, #2D o 1D
            features=features1, #valores de los pixeles (mismo shape que shap_values)
            feature_names=[f"Feature {i}" for i in range(20)],
            show=False,
            matplotlib=False, #para poner true shap_values y features tienen q llevar el flatten para ser 1D. 
                            #habria que intentar que sea en 2D, lo que implica matplotlib=False.  
        )
        html_path = os.path.join(experiment_folder_prueba, "force.html")
        shap.save_html(html_path, force_plot)
        if (agent=="dron1_0"):
            gv.path_image_shap_dron1_prueba = html_path
            #gv.path_image_shap_dron1_experimento = os.path.join(experiment_folder_prueba, f'experimento1.png')

        else:
            gv.path_image_shap_dron2_prueba = html_path
            #gv.path_image_shap_dron2_experimento = os.path.join(experiment_folder_prueba, f'experimento.png')
        

        #waterfall solo hace predicciones individuales!! (i,j,k) random para ver tb interpretabilidad local
        #shap.plots.heatmap(shap_values=shap_values,instance_order=shap_values.values[true_action],feature_values=shap_values.data[0])
        #shap.plots.image_to_text(shap_values=shap_values.values) 
        #shap.bar_plot(shap_values=shap_values,max_display=4,show=False) 
        #shap.waterfall_plot(shap_values=shap_values[true_action])
        #shap.plots.beeswarm(shap_values=shap_values)
        '''
        plt.violinplot(sublistas,showmeans=True)
        plt.xticks([1, 2, 3, 4], [f"Action {i+1}" for i in range(4)])
        plt.ylabel("SHAP Value")
        plt.title("Violin Plot de SHAP por Acción")
        '''
        #plt.show() #si lo quito me da raro el violín
        
        #fig, ax = plt.subplots(figsize=(8, 6))




        shap.violin_plot(
            shap_values=sublistas_con_ruido, #2D 
            features=features1, 
            plot_type='violin',
            #feature_names=[f"Action {i+1}" for i in range(4)],
            show=False,
            #plot_size=0.1,
            color_bar=True 

        )
        plt.subplots_adjust(left=0.3) 
        plt.savefig(os.path.join(experiment_folder_prueba,f'violin.png'))
        plt.close()
    
        if (agent=="dron1_0"):
            #gv.path_image_shap_dron1_prueba = os.path.join(experiment_folder_prueba, f'prueba1.png')
            gv.path_image_shap_dron1_experimento = os.path.join(experiment_folder_prueba, f'violin.png')

        else:
            #gv.path_image_shap_dron2_prueba = os.path.join(experiment_folder_prueba, f'prueba.png')
            gv.path_image_shap_dron2_experimento = os.path.join(experiment_folder_prueba, f'violin.png')
         
    
        print("Min sublistas:", np.min(sublistas.flatten()))
        print("Max sublistas:", np.max(sublistas.flatten()))
        print("Min features1:", np.min(features1.flatten()))
        print("Max features1:", np.max(features1.flatten()))
    
    
    
    
    def omnixai(self,obs,model,act,agent):
        #print(obs.shape)
        #print(type(image_pil))
        #print(act)
        print(agent)
        obs_scaled_01 = (obs + 1) / 2.0 # Change the range of obs from -1 a 1 to 0-1
        obs_gray = np.mean(obs_scaled_01, axis=-1) # Change to gray scale
        obs_rgb = np.array(lime_image.gray2rgb(obs_gray) * 255, dtype=np.uint8)
        obs_rgb2 = np.expand_dims(obs_rgb, axis=0)
        
        print(type(obs_scaled_01))
        
        class sb3Wrapper(nn.Module):
            def __init__(self, model):
                super(sb3Wrapper,self).__init__()
                self.fextractor=model.policy.features_extractor
                self.extractor = model.policy.mlp_extractor
                self.policy_net = model.policy.mlp_extractor.policy_net
                self.action_net = model.policy.action_net

            def forward(self,x):
                x = self.fextractor(x)
                x = self.policy_net(x)
                x = self.action_net(x)
                return x

        data = torch.FloatTensor(obs)
        model = sb3Wrapper(model)
        #explainer = shap.DeepExplainer(model, data)
        #shap_vals= explainer.shap_values(data)

        print(model)
        

        device = "cuda" if torch.cuda.is_available() else "cpu"
        #print(type(obs_rgb))
        #preprocess = lambda obs_rgb: np.expand_dims(rgb2gray(obs_rgb / 255.0) * 2.0 - 1.0, axis=-1)

        
        transform = transforms.Compose([
            transforms.ToTensor(),

            #transforms.Resize((20,20))
            #transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])
        preprocess = lambda ims: torch.stack([transform(im.to_pil()) for im in ims])
        #print(transform.shape)


        postprocess = lambda logits: torch.nn.functional.softmax(logits, dim=1)
        print(model.action_net)
        
        #print(model.policy) #para ver las capas del modelo
        
        explainer = VisionExplainer(
            #explainers=["gradcam", "lime", "ig", "ce", "feature_visualization"],
            explainers=["ig","ce","cem","guidedbp","smoothgrad"],
            #explainers=["lime"], #con lime problemas de tamaños en el modelo//shap tb da problemas 
            mode="classification",
            model=model,                # An image classification model, e.g., ResNet50
            preprocess=preprocess,     # The preprocessing function (OPCIONAL)
            postprocess=postprocess,       # The postprocessing function (OPCIONAL)
            #OPCIONAL:
            #params={
                
                # Set the target layer for GradCAM
                #"gradcam": {"target_layer": model.action_net},
                # Set the objective for feature visualization
                #"feature_visualization": 
                    #{"objectives": [{"layer": model.layer4[-3], "type": "channel", "index": list(range(6))}]}
            
            #},
        )
        print(f"shape obs_rg2:{obs_rgb2.shape}")
        print(obs_rgb.shape)
        #print(type(obs_rgb2))
        #print(model)
        #print(model.predict)
        #print(gg.shape)
        obs_gray2=np.expand_dims(obs_gray,axis=0)
        obs_gray3=np.expand_dims(obs_gray2,axis=3)
        print(obs_gray3.shape)
        print(obs_gray2)

        gg=transforms.ToTensor()(obs_gray2)
        #obs_rgb_=np.transpose(obs_rgb,(2,0,1))
        #obs_rgb2_=np.expand_dims(obs_rgb_,axis=0)
        #print(obs_rgb_.shape)
        obs_gray2=255*obs_gray2
        img=OmniImage(data=obs_gray2,batched=True)
        print(img.image_shape) #obs_gray2 shape (1,20,20)
        #img=img.to_numpy()
        #print(type(img))
        # Generate explanations of GradCAM, LIME, IG and CE
        #obs_rgb2 = obs_rgb2.astype(np.float32)
        local_explanations = explainer.explain(img)
        print(type(local_explanations))
        # Generate explanations of feature visualization
        global_explanations = explainer.explain_global()
        # Launch the dashboard
        #return [local_explanations,img]
        
        
        dashboard = Dashboard(
            instances=img,
            local_explanations=local_explanations,
            #global_explanations=global_explanations,
            #class_names=['acción1','acción2','acción3','acción4']
            
            
            
        )
        dashboard.show()
        #webbrowser.open_new_tab('http://127.0.0.1:8050') PRUEBA DE LO QUE SE ABRE AL DESCOMENTAR
        
        #No se puede abrir el dashboard de forma automática porque el .show() bloquea las siguientes líneas de código.
        #Para que las siguientes líneas se ejecuten, hay que "cerrar" el .show(). El hecho de cerrarlo hace que la
        #url http://127.0.0.1:8050 ya no esté disponible.



    
    def saliency_ic(self,obs,prediction,agent,act,features_extractor,model):
        print("Saliency: integrated gradients")
        print(agent)
        timestamp = datetime.now().strftime("%m%d_%H%M%S")
        # 1 Create experiment folder
        experiment_folder = os.path.join(self.directory, 'S_IG')
        os.makedirs(experiment_folder, exist_ok=True)        
        experiment_folder = os.path.join(experiment_folder, f'{agent}_{timestamp}')
        os.makedirs(experiment_folder, exist_ok=True)

        # Convert obs into obs_rgb
        obs_scaled_01 = (obs + 1) / 2.0 # Change the range of obs from -1 a 1 to 0-1
        obs_gray = np.mean(obs_scaled_01, axis=-1) # Change to gray scale
        obs_rgb = np.array(lime_image.gray2rgb(obs_gray) * 255, dtype=float) # Change from  0-1 to 0-255
        plt.imshow(obs_rgb)
        plt.title('Original Image')         
        plt.savefig(os.path.join(experiment_folder, f'S_IG_Original.png'))

        # Method
        def call_model_function(obs_rgb, call_model_args=None, expected_keys=None):          
            image = tf.convert_to_tensor(obs_rgb)
            with tf.GradientTape() as tape:            
                tape.watch(image)
                # From OBS_RGB to obs
                obs_scaled_01 = rgb2gray(obs_rgb / 255.0) * 2.0 - 1.0
                # Verify that obs_scaled_01 has 3D
                obs_scaled_01 = np.expand_dims(obs_scaled_01, axis=-1)
       
                image = torch.from_numpy(obs_scaled_01)
                image_out = features_extractor(image)
                features = image_out.numpy()
                features = np.reshape(features, (image.shape[0],image.shape[1],image.shape[2],1))
                features_scaled_01 = (features + 1) / 2.0 # Change the range of obs from -1 a 1 to 0-1
                features_gray = np.mean(features_scaled_01, axis=-1) # Change to gray scale
                features_rgb_float = np.array(lime_image.gray2rgb(features_gray) * 255, dtype=float) # Change from  0-1 to 0-255
                gradients = features_rgb_float
                #gradients = obs_rgb
                # #gradients = np.array(tape.gradient(outputs_tensor,image))
                #print(gradients.shape)  
                return {saliency.base.INPUT_OUTPUT_GRADIENTS: gradients,
                        saliency.base.CONVOLUTION_LAYER_VALUES: gradients,
                        saliency.base.CONVOLUTION_OUTPUT_GRADIENTS: gradients}

       # NO MODEL VANILLA GRADIENT & SMOOTHGRAD--------------------------------------------------------------------------------------------------------------------------------  
        # Construct the saliency object. This alone doesn't do anthing.
        IntegratedGradients = saliency.IntegratedGradients()
        baseline = np.zeros(obs_rgb.shape)
        # Compute the vanilla mask and the smoothed mask.
        call_model_args=[]
        vanilla_mask_3d = IntegratedGradients.GetMask(obs_rgb, call_model_function, call_model_args, x_steps=15, x_baseline=baseline, batch_size=10)
        smoothgrad_mask_3d = IntegratedGradients.GetSmoothedMask(obs_rgb, call_model_function, call_model_args, x_steps=15, x_baseline=baseline, batch_size=10)
        # Call the visualization methods to convert the 3D tensors to 2D grayscale.
        vanilla_mask_grayscale = saliency.VisualizeImageGrayscale(vanilla_mask_3d)
        smoothgrad_mask_grayscale = saliency.VisualizeImageGrayscale(smoothgrad_mask_3d)

        plt.imshow(vanilla_mask_grayscale, cmap=plt.cm.gray, vmin=0, vmax=1)
        plt.title("Vanilla Gradient")        
        plt.savefig(os.path.join(experiment_folder, f'S_IG_Vanilla.png'))        
        plt.imshow(smoothgrad_mask_grayscale, cmap=plt.cm.gray, vmin=0, vmax=1)
        plt.title("SmoothGrad")          
        plt.savefig(os.path.join(experiment_folder, f'S_IG_SmoothGrad.png'))

        # MODEL VANILLA GRADIENT & SMOOTHGRAD---------------------------------------------------------------------------------------------------------------------------------------
        call_model_args=[]
        vanilla_mask_3d = IntegratedGradients.GetMask(obs_rgb, call_model_function, call_model_args)
        smoothgrad_mask_3d = IntegratedGradients.GetSmoothedMask(obs_rgb, call_model_function, call_model_args)
        # Call the visualization methods to convert the 3D tensors to 2D grayscale.
        vanilla_mask_grayscale = saliency.VisualizeImageGrayscale(vanilla_mask_3d)
        smoothgrad_mask_grayscale = saliency.VisualizeImageGrayscale(smoothgrad_mask_3d)

        plt.imshow(vanilla_mask_grayscale, cmap=plt.cm.gray, vmin=0, vmax=1)
        plt.title("Vanilla Gradient")        
        plt.savefig(os.path.join(experiment_folder, f'S_IG_Vanilla_model.png'))        
        plt.imshow(smoothgrad_mask_grayscale, cmap=plt.cm.gray, vmin=0, vmax=1)
        plt.title("SmoothGrad")          
        plt.savefig(os.path.join(experiment_folder, f'S_IG_SmoothGrad_model.png'))


        # MODEL XRAI Full--------------------------------------------------------------------------------------------------------------------------------------------------
        # # Construct the saliency object. This alone doesn't do anthing.
        xrai_object = saliency.XRAI()
        call_model_args=[]
        # Compute XRAI attributions with default parameters
        xrai_attributions = xrai_object.GetMask(obs_rgb, call_model_function, call_model_args, batch_size=10)

        plt.imshow(xrai_attributions, cmap='inferno')  # Ajusta el cmap según tus preferencias
        plt.title('XRAI Heatmap model')
        plt.savefig(os.path.join(experiment_folder, f'S_IG_Heatmap_XRAI_model.png'))

        # Show most salient 30% of the image
        mask = xrai_attributions >= np.percentile(xrai_attributions, 70)
        im_mask = np.array(obs_rgb)
        im_mask[~mask] = 0

        # plt.subplot(ROWS, COLS, 3)
        plt.imshow(im_mask)
        plt.title('Top 30% model')
        plt.savefig(os.path.join(experiment_folder, f'S_IG_XRAI_30%_model.png'))

      
        # MODEL XRAI Fast----------------------------------------------------------------------------------------------------------------------------------------------
        # Create XRAIParameters and set the algorithm to fast mode which will produce an approximate result.
        xrai_params = saliency.XRAIParameters()
        xrai_params.algorithm = 'fast'
        call_model_args=[]
    
        xrai_object = saliency.XRAI()        
        # # Compute XRAI attributions with fast algorithm
        xrai_attributions_fast = xrai_object.GetMask(obs_rgb, call_model_function, call_model_args, extra_parameters=xrai_params, batch_size=20)

        plt.imshow(xrai_attributions_fast, cmap='inferno')  # Ajusta el cmap según tus preferencias
        plt.title('XRAI Heatmap')
        plt.colorbar()  # Añade una barra de color para referencia
        plt.savefig(os.path.join(experiment_folder, f'S_IG_Heatmap_XRAI_fast_model.png'))

        # Show most salient 30% of the image
        mask = xrai_attributions_fast >= np.percentile(xrai_attributions_fast, 70)
        im_mask = np.array(obs_rgb)
        im_mask[~mask] = 0
        plt.imshow(im_mask)
        plt.title('Top 30%')
        plt.savefig(os.path.join(experiment_folder, f'S_IG_XRAI_30%_fast_model.png'))

        # MODEL Grad Cam-------------------------------------------------------------------------------------------------------------------------------------------------------------------
        # Construct the saliency object. This alone doesn't do anthing.
        grad_cam = saliency.GradCam()
        call_model_args=[]
        
        # Compute the Grad-CAM mask and Smoothgrad+Grad-CAM mask.
        grad_cam_mask_3d = grad_cam.GetMask(obs_rgb, call_model_function, call_model_args)
        smooth_grad_cam_mask_3d = grad_cam.GetSmoothedMask(obs_rgb, call_model_function, call_model_args)

        # Call the visualization methods to convert the 3D tensors to 2D grayscale.
        grad_cam_mask_grayscale = saliency.VisualizeImageGrayscale(grad_cam_mask_3d)
        smooth_grad_cam_mask_grayscale = saliency.VisualizeImageGrayscale(smooth_grad_cam_mask_3d)

        plt.imshow(grad_cam_mask_grayscale, cmap='gray')
        plt.title('Grad-CAM')
        plt.savefig(os.path.join(experiment_folder, f'S_IG_Grad-CAM_model.png'))

        # plt.subplot(ROWS, COLS, 2)
        plt.imshow(smooth_grad_cam_mask_grayscale, cmap='gray')
        plt.title('Smoothgrad Grad-CAM')
        plt.savefig(os.path.join(experiment_folder, f'S_IG_Smoothgrad Grad-CAM_model.png'))


        # MODEL Blur IG-----------------------------------------------------------------------------------------------------------------------------------------------------------------
        # Construct the saliency object. This alone doesn't do anthing.
        blur_ig = saliency.BlurIG()

        obs_rgb_f = obs_rgb.astype(np.float32)
        # Compute the vanilla mask and the Blur IG mask.
        blur_ig_mask_3d = blur_ig.GetMask(obs_rgb_f, call_model_function, call_model_args, batch_size=20)

        # Call the visualization methods to convert the 3D tensors to 2D grayscale.
        blur_ig_mask_grayscale = saliency.VisualizeImageGrayscale(blur_ig_mask_3d)

        plt.imshow(blur_ig_mask_grayscale, cmap='gray')
        plt.title('Blur Integrated Gradients')
        plt.savefig(os.path.join(experiment_folder, 'Blur Integrated Gradients_model.png'))

        # NO MODEL Guided IG-------------------------------------------------------------------------------------------------------------------------------------------------------------------
        # Construct the saliency object. This doesn't yet compute the saliency mask, it just sets up the necessary ops.
        guided_ig = saliency.GuidedIG()
        call_model_args=[]
        
        # Baseline is a black image for vanilla integrated gradients.
        baseline = np.zeros(obs_rgb.shape)

        obs_rgb_f = obs_rgb.astype(np.float32)
        baseline_f = baseline.astype(np.float32)

        # Compute the Guided IG mask.
        guided_ig_mask_3d = guided_ig.GetMask(obs_rgb_f, call_model_function, call_model_args, x_steps=25, x_baseline=baseline_f, max_dist=1.0, fraction=0.5)

        # Call the visualization methods to convert the 3D tensors to 2D grayscale.
        guided_ig_mask_grayscale = saliency.VisualizeImageGrayscale(guided_ig_mask_3d)

        plt.imshow(guided_ig_mask_grayscale)
        plt.title('Guided IG')
        plt.savefig(os.path.join(experiment_folder, f'S_IG_Guided_IG.png'))

        plt.close()
    